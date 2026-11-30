"""31 Aug 2021 Shift 1, Physics (Q1-Q30), from Resonance's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2021-08-31-s1-phy")
q, img, at = paper.q, paper.img, paper.at

NUM_NOTE = "The PDF numbers the numerical-value questions 1 to 10 again after the single-choice questions 1 to 20; they are numbered 21 to 30 here."

at(2)

q(1, "System of Particles and Rotational Motion",
  p("Angular momentum of a single particle moving with constant speed along circular path"),
  opts("Changes in magnitude but remains same in the direction", "is zero",
       "remains same in magnitude and direction", "remains same in magnitude but changes in the direction"),
  ["C"],
  p(img(1, 2, (170, 640, 330, 765), "a circle of radius r with a particle of mass m on its rim, the velocity V drawn upward along the tangent and the radius r drawn to the centre"),
    r"\(\vec{L} = \vec{r} \times \vec{p} = \vec{r} \times m\vec{v}\)"))

q(2, "Work, Energy and Power",
  p(r"A body of mass M moving at speed \(V_0\) collides elastically with a mass 'm' at rest. After the collision, the two masses move at angles \(\theta_1\) and \(\theta_2\) with respect to the initial direction of motion of the body of mass M. The largest possible value of the ratio M/m, for which the angles \(\theta_1\) and \(\theta_2\) will be equal, is :"),
  opts("1", "4", "2", "3"),
  ["D"],
  p(img(2, 2, (170, 1080, 545, 1250), "mass M moving towards a mass m at rest; after the collision M moves off with speed v1 at angle theta above the initial direction and m with speed v2 at angle theta below it"),
    "Linear momentum conservation",
    "(i) y-direction",
    r"\(mv_2\sin\theta = mv_1\sin\theta\)",
    r"\(mv_2 = mv_1\) .......(1)",
    "(ii) x-direction",
    r"\(mv_0 = mv_2\cos\theta + mv_1\cos\theta\) .......(2)",
    "from (1) and (2)",
    r"\(mv_0 = mv_2\cos\theta + mv_2\cos\theta\)",
    r"\(mv_0 = 2mv_2\cos\theta\) .......(3)",
    r"(iii) \(e = 1\) given",
    r"\(\frac{v_2 - v_1\cos 2\theta}{v_0\cos\theta} = 1\)",
    r"\(v_2 - v_1\cos 2\theta = v_0\cos\theta\) .......(4)",
    r"\(v_2 - \frac{m}{M}v_2\cos 2\theta = v_0\cos\theta\)",
    r"\(v_2\left[1 - \frac{m}{M}\cos 2\theta\right] = v_0\cos\theta\)",
    r"\(\frac{mv_0}{2m\cos\theta}\left[1 - \frac{m}{M}\cos 2\theta\right] = v_0\cos\theta\)",
    r"\(M - m\cos 2\theta = 2m\cos^2\theta\) ;",
    r"\(M = 2m\cos^2\theta + m(2\cos^2\theta - 1)\)",
    r"\(\frac{M}{m} = 4\cos^2\theta - 1\)",
    r"\(\left(\frac{M}{m}\right)_{max} = 4 - 1 = 3\)"))

at(3)

q(3, "Alternating Current",
  p(r"In an ac circuit, an inductor, a capacitor and a resistor are connected in series with \(X_L = R = X_C\). Impedance of this circuit is :"),
  opts(r"\(R\sqrt{2}\)", "R", r"\(2R^2\)", "Zero"),
  ["B"],
  p(r"\(Z = \sqrt{(X_L - X_C)^2 + R^2}\)",
    r"\(Z = R\)"))

q(4, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p(r"In the following logic circuit the sequence of the inputs A, B are (0, 0), (0, 1), (1, 0) and (1, 1). The output Y for this sequence will be:",
    img(4, 3, (385, 1150, 720, 1300), "a logic circuit: inputs A and B feed an AND gate and an OR gate; their outputs P and Q feed a NAND gate with output Y")),
  opts("0, 0, 1, 1", "1, 0, 1, 0", "0, 1, 0, 1", "1, 1, 1, 0"),
  ["D"],
  p("A B Y",
    "0 0 1",
    "0 1 1",
    "1 0 1",
    "1 1 0"))

at(4)

q(5, "Thermodynamics",
  p(r"A reversible engine has an efficiency of \(\frac{1}{4}\). If the temperature of the sink is reduced by 58&deg;C, its efficiency becomes double. Calculate the temperature of the sink:"),
  opts(r"180.4&deg; C", r"382&deg;C", r"174&deg;C", r"280&deg;C"),
  ["C"],
  p(r"\(\eta = 1 - \frac{T_L}{T_H}\)",
    r"\(\frac{1}{4} = 1 - \frac{T_L}{T_H}\)",
    r"\(\frac{T_L}{T_H} = \frac{3}{4}\)",
    r"\(2\eta = \frac{1}{2} = 1 - \frac{T_L - 58}{T_H}\)",
    r"\(\frac{T_L - 58}{T_H} = \frac{1}{2}\)",
    r"\(\frac{T_L}{T_L - 58} = \frac{3/4}{1/2}\)",
    r"\(2T_L = 3T_L - 174\)",
    r"\(T_L = 174\ ^\circ\)C"))

q(6, "Units and Measurement",
  p("Match List-I with List-II.",
    "List-I: (a) Torque, (b) Impulse, (c) Tension, (d) Surface tension",
    r"List-II: (i) \(MLT^{-1}\), (ii) \(MT^{-2}\), (iii) \(ML^2T^{-2}\), (iv) \(MLT^{-2}\)",
    "Choose the most <b>appropriate</b> answer from the option given below:"),
  opts("(a)-(iii), (b)-(iv), (c)-(i), (d)-(ii)", "(a)-(ii), (b)-(i), (c)-(iv), (d)-(iii)",
       "(a)-(i), (b)-(iii), (c)-(iv), (d)-(ii)", "(a)-(iii), (b)-(i), (c)-(iv), (d)-(ii)"),
  ["D"],
  None)

at(5)

q(7, "Nuclei",
  p("A sample of a radioactive nucleus A disintegrates to another radioactive nucleus B, which in turn disintegrates to some other stable nucleus C. Plot of a graph showing the variation of number of atoms of nucleus B versus time is : (Assume that at t = 0, there are no B atoms in the sample)"),
  opts(img(7, 5, (200, 320, 305, 425), "graph of number of atoms against time: starts high and falls steadily, concave up"),
       img(7, 5, (415, 320, 525, 425), "graph of number of atoms against time: rises linearly and then stays constant"),
       img(7, 5, (630, 320, 735, 425), "graph of number of atoms against time: rises linearly to a peak and then falls linearly"),
       img(7, 5, (850, 320, 960, 425), "graph of number of atoms against time: starts at zero, rises to a smooth maximum and then falls off")),
  ["D"],
  p(r"A \(\xrightarrow{\lambda}\) B \(\xrightarrow{\lambda}\) C",
    r"t = 0: \(N_0\), 0, 0",
    r"t = t: \(N_0e^{-\lambda t}\), N, \(N_C\)",
    r"Where \(\lambda\) = decay constant",
    r"\(\frac{dN}{dt}\) = decay rate of A &minus; decay rate of B",
    r"\(= \lambda N_0e^{-\lambda t} - \lambda N\)",
    r"\(\frac{dN}{dt}\) = slope of N v/s t graph",
    r"\(\frac{d^2N}{dt^2} = -\lambda N_0e^{-\lambda t}(-\lambda) - \lambda = -\lambda\,[\lambda N_0e^{-\lambda t} + 1]\)",
    r"\(\frac{d^2N}{dt^2}\) = &minus;ve so graph is (a)"),
  note="The solution ends 'so graph is (a)', which is not one of the numbered options; the answer key is (4).")

q(8, "Ray Optics and Optical Instruments",
  p("An object is placed at the focus of concave lens having, focal length f. What is the magnification and distance of the image from the optical centre of the lens?"),
  opts(r"\(\frac{1}{2}, \frac{f}{2}\)", r"\(\frac{1}{4}, \frac{f}{4}\)", r"\(1, \infty\)", r"very high, \(\infty\)"),
  ["A"],
  p(r"\(\frac{1}{F} = \frac{1}{v} - \frac{1}{u}\)",
    r"Put \(u = -f\), \(F = -f\)",
    r"\(\frac{1}{-f} = \frac{1}{v} - \frac{1}{-f}\) ; \(\frac{-1}{f} = \frac{1}{f} - \frac{1}{v}\) ; \(\frac{-2}{f} = \frac{1}{v} \Rightarrow v = -\frac{f}{2}\)",
    r"Magnification \(= v/u = \frac{-f}{2(-f)} = \frac{1}{2}\)"))

at(6)

q(9, "Gravitation",
  p(r"The masses and radii of the earth and moon are \((M_1, R_1)\) and \((M_2, R_2)\) respectively. Their centers are at a distance r apart. Find the minimum escape velocity for a particle of mass m to be projected from the middle of these two masses :"),
  opts(r"\(V = \frac{1}{2}\sqrt{\frac{2G(M_1 + M_2)}{r}}\)", r"\(V = \sqrt{\frac{4G(M_1 + M_2)}{r}}\)",
       r"\(V = \frac{\sqrt{2G}(M_1 + M_2)}{r}\)", r"\(V = \frac{1}{2}\sqrt{\frac{4G(M_1 + M_2)}{r}}\)"),
  ["B"],
  p(img(9, 6, (170, 400, 670, 538), "the earth (M1, R1) and the moon (M2, R2) a distance r apart; a particle of mass m at the midpoint is projected perpendicular to the line joining them with escape velocity Ve, total energy E = 0"),
    r"\(-\left(\frac{GM_1}{r/2} + \frac{GM_2}{r/2}\right)m + \frac{1}{2}mv_e^2 = 0\)",
    r"\(V_e = \sqrt{\frac{4G(M_1 + M_2)}{r}}\)"))

q(10, "Ray Optics and Optical Instruments",
  p(r"Two plane mirror \(M_1\) and \(M_2\) are at right angle to each other shown. A point source 'P' is placed at 'a' and '2a' meter away from \(M_1\) and \(M_2\) respectively. The shortest distance between the images thus formed is: (Take \(\sqrt{5} = 2.3\))",
    img(10, 6, (520, 820, 670, 985), "two plane mirrors M1 (vertical, on the left) and M2 (horizontal, at the bottom) meeting at a right angle; a point source P is a distance a from M1 and 2a from M2")),
  opts("4.6a", r"\(2\sqrt{10}\,a\)", "3a", "2.3a"),
  ["A"],
  p(img(10, 6, (170, 1115, 450, 1315), "the two mirrors meeting at right angles with the source at O, a from the vertical mirror and 2a above the horizontal one; images I1 and I2 lie a beyond the vertical mirror and 2a below the horizontal mirror"),
    r"Distance between \(I_1\) and \(I_2 = \sqrt{(4a)^2 + (2a)^2} \approx 4.6a\)"))

at(7)

q(11, "Moving Charges and Magnetism",
  p(r"Consider a galvanometer shunted with 5\(\Omega\) resistance and 2% of current passes through it. What is the resistance of the given galvanometer?"),
  opts(r"226\(\Omega\)", r"245\(\Omega\)", r"344\(\Omega\)", r"300\(\Omega\)"),
  ["B"],
  p(img(11, 7, (170, 340, 640, 500), "a current I splits into a branch through the galvanometer G of resistance RG carrying IG and a branch through a 5 ohm shunt carrying I2, and rejoins as I1"),
    r"\(I_G = \frac{2}{100} \times I\) (Given)",
    r"\(I_G = \frac{5\Omega}{(R_G + 5\Omega)} \times I\)",
    r"\(\frac{5}{R_G + 5} = \frac{1}{50} \Rightarrow 250 = R_G + 5 \Rightarrow R_G = 245\ \Omega\)"))

q(12, "Motion in a Plane",
  p("A helicopter is flying horizontally with a speed v at an altitude h has to drop a food packet for a man on the ground. What is the distance of helicopter from the man when the food packet is dropped ?"),
  opts(r"\(\sqrt{\frac{2ghv^2 + 1}{h^2}}\)", r"\(\sqrt{2ghv^2 + h^2}\)", r"\(\sqrt{\frac{2gh}{v^2}} + h^2\)", r"\(\sqrt{\frac{2v^2h}{g} + h^2}\)"),
  ["D"],
  p(img(12, 7, (170, 970, 480, 1140), "an aeroplane at height h moving horizontally with speed v drops a packet that follows a curved path down to a man standing on the ground"),
    "The aeroplane imparts v velocity to the food packet horizontally when dropping.",
    r"Horizontal range of food packet \(= v \times \sqrt{\frac{2h}{g}}\)",
    r"Also, Horizontal distance, travelled by aeroplane \(= v \times \sqrt{\frac{2h}{g}}\)",
    "thus, vertical distance between aeroplane and person = h",
    r"distance \(= \sqrt{\frac{2v^2h}{g} + h^2}\)"),
  note="In option (3) the square root covers only the fraction 2gh/v², and h² is outside it, as printed.")

at(8)

q(13, "Dual Nature of Radiation and Matter",
  p(r"A moving proton and electron have the same de-Broglie wavelength. If K and P denote the K.E. and momentum respectively. Then choose the correct option :"),
  opts(r"\(K_p \lt K_e\) and \(P_p = P_e\)", r"\(K_p \gt K_e\) and \(P_p = P_e\)",
       r"\(K_p = K_e\) and \(P_p = P_e\)", r"\(K_p \lt K_e\) and \(P_p \lt P_e\)"),
  ["A"],
  p(r"\(\lambda_{deb} = \frac{h}{p} = \frac{h}{\sqrt{2m\,K.E.}}\)",
    r"If \(\lambda\) is same the P will be same",
    r"\(KE \propto 1/m\)",
    r"\(m_p \gt m_e \Rightarrow K_p \lt K_e\)"))

q(14, "Kinetic Theory",
  p(r"For an ideal gas the instantaneous change in pressure 'p' with volume 'v' is given by the equation dp/dv = &minus;ap. If p = \(p_0\) at v = 0 is the given boundary condition, then the maximum temperature one mole of gas can attain is : (Here R is the gas constant)"),
  opts(r"\(\frac{ap_0}{eR}\)", r"\(\frac{p_0}{aeR}\)", r"infinity", r"0&deg;C"),
  ["B"],
  p(r"\(\frac{dP}{dV} = -aP\)",
    r"\(\int_{P_0}^{P}\frac{dP}{P} = -\int_0^V a\,dV \Rightarrow \ln\frac{P}{P_0} = -aV\)",
    r"\(P = P_0e^{-aV}\)",
    r"Now, PV = RT (as n = 1)",
    r"\(P + V\frac{dP}{dV} = R\frac{dT}{dV}\) [for maximum T, \(\frac{dT}{dV} = 0\)]",
    r"\(P - aPV = 0 \Rightarrow V = \frac{1}{a}\).",
    r"Thus, \(T = \frac{PV}{R} = \frac{P_0e^{-1}}{Ra} = \frac{P_0}{eRa}\)"))

q(15, "Moving Charges and Magnetism",
  p("A coil having N turns is wound tightly in the form of a spiral with inner and outer radii 'a' and 'b' respectively. Find the magnetic field at centre, when a current I passes through coil :"),
  opts(r"\(\frac{\mu_0I}{a(a - b)}\left[\frac{1}{a} - \frac{1}{b}\right]\)", r"\(\frac{\mu_0IN}{2(b - a)}\log_e\!\left(\frac{b}{a}\right)\)",
       r"\(\frac{\mu_0I}{8}\left[\frac{a + b}{a - b}\right]\)", r"\(\frac{\mu_0I}{8}\left(\frac{a - b}{a + b}\right)\)"),
  ["B"],
  p(img(15, 9, (170, 140, 440, 395), "a flat spiral coil of many turns drawn as concentric circles about the origin, with inner radius a, outer radius b, current I, and x and y axes"),
    r"\(B = \int\frac{\mu_0\,dN\,i}{2x} = \int\frac{\mu_0\left(\frac{N}{b - a}dx\right)i}{2x} = \frac{\mu_0Ni}{2(b - a)}\ln\frac{b}{a}\)"))

at(9)

q(16, "Mechanical Properties of Solids",
  p(r"A uniform heavy rod of weight 10 kg ms<sup>&minus;2</sup>, cross-sectional area 100 cm<sup>2</sup> and length 20 cm is hanging from a fixed support. Young modulus of the material of the rod is \(2 \times 10^{11}\) Nm<sup>&minus;2</sup>. Neglecting the lateral contraction, find the elongation of rod due to its own weight :"),
  opts(r"\(4 \times 10^{-8}\) m", r"\(5 \times 10^{-10}\) m", r"\(2 \times 10^{-9}\) m", r"\(5 \times 10^{-8}\) m"),
  ["B"],
  p(r"Elongation due to self weight \(= \frac{wl}{2YA}\)",
    r"\(= \frac{10 \times 0.2}{2 \times 2 \times 10^{11} \times 100 \times 10^{-4}} = 5 \times 10^{-10}\) m"))

q(17, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p("Choose the correct waveform that can represent the voltage across R of the following circuit, assuming the diode is ideal one:",
    img(17, 9, (455, 905, 735, 1060), "a circuit with an ideal diode D, a resistor R and a 3 V battery in series with an ac source Vi = 10 sin omega t")),
  opts(img(17, 9, (205, 1062, 460, 1218), "voltage against time with dotted lines at +3 and -3: a full sine wave drawn solid for the positive half and dotted for the negative half, with the solid curve starting at the top of the axis"),
       img(17, 9, (640, 1062, 890, 1218), "voltage against time with dotted lines at +3 and -3: the sine wave is dotted for the positive half and solid for the negative half, with a flat solid line along the axis for the rest"),
       img(17, 9, (205, 1220, 460, 1385), "voltage against time with dotted lines at +3 and -3: solid sine curve above the +3 level from the start, falling to the axis and continuing dotted below, then solid again above +3"),
       img(17, 9, (640, 1220, 890, 1385), "voltage against time with dotted lines at +3 and -3: solid sine curve above the +3 level, dotted where it dips below, and solid again as it rises above +3")),
  ["D"],
  p(img(17, 10, (410, 185, 830, 425), "the circuit with the diode (P to N) in series with the resistor R and the 3 V battery V2, driven by the source V1 = 10 sin omega t"),
    "Current will flow from the diode when diode is in forward biased.",
    r"Thus \(\Delta V = (10\sin\omega t - 3)\) V and \(\Delta V\) will be 'zero', when diode is reverse biased.",
    img(17, 10, (385, 505, 800, 750), "voltage against time with dotted lines at +3 and -3: a sine wave drawn solid where it is above +3, dotted where it falls below, matching option (4)")),
  note="The figures of the four options are described from the picture; the printed answer is (4), which matches the working's graph.")

at(10)

q(18, "Electric Charges and Fields",
  p(r"Two particles A and B having charges 20 \(\mu\)C and &minus;5 \(\mu\)C respectively are held fixed with a separation of 5 cm. At what position a third charged particle should be placed so that it does not experience a net electric force?",
    img(18, 10, (470, 870, 720, 935), "charge 20 microcoulomb at A and charge minus 5 microcoulomb at B, 5 cm apart")),
  opts("At midpoint between two charges", r"At 1.25 cm from a &minus;5 \(\mu\)C between two charges",
       r"At 5 cm from 20 \(\mu\)C on the left side of system", r"At 5 cm from &minus;5 \(\mu\)C on the right side"),
  ["D"],
  p(img(18, 11, (170, 150, 480, 215), "charges +20 microcoulomb and -5 microcoulomb 5 cm apart"),
    r"Charge should be placed near &minus; 5 \(\mu\)C at x distance",
    img(18, 11, (170, 245, 490, 335), "charges +20 microcoulomb and -5 microcoulomb 5 cm apart, and a third charge Q a distance x to the right of the -5 microcoulomb charge"),
    r"\(\frac{K(20)Q}{(5 + x)^2} = \frac{K(5)Q}{x^2}\)",
    r"\(4x^2 = (5 + x)^2\)",
    r"\(4x^2 = 25 + x^2 + 10x\)",
    r"\(3x^2 - 10x - 25 = 0 \Rightarrow x = 5\)"),
  note="The Hindi text of option (3) says right (दाहिनी) where the English says left.")

at(11)

q(19, "Electromagnetic Induction",
  p(r"A small square loop of side 'a' and one turn is placed inside a larger square loop of side b and one turn (\(b \gg a\)). The two loops are coplanar with their centres coinciding. If a current I is passed in the square loop of side 'b', then the coefficient of mutual inductance between the two loops is:"),
  opts(r"\(\frac{\mu_0}{4\pi}8\sqrt{2}\frac{b^2}{a}\)", r"\(\frac{\mu_0}{4\pi}\frac{8\sqrt{2}}{b}\)",
       r"\(\frac{\mu_0}{4\pi}\frac{8\sqrt{2}}{a}\)", r"\(\frac{\mu_0}{4\pi}8\sqrt{2}\frac{a^2}{b}\)"),
  ["D"],
  p(img(19, 11, (170, 740, 480, 890), "one side of the large square loop seen from the centre: a triangle with 45 degree base angles at both ends of the side and height b/2"),
    r"\(B = 4 \times \frac{\mu_0 i}{4\pi\left(\frac{b}{2}\right)}\sqrt{2} \Rightarrow B = \frac{2\sqrt{2}\mu_0 i}{\pi b}\)",
    r"\(\Rightarrow \phi = MI \Rightarrow BA = MI\)",
    r"\(\Rightarrow \frac{2\sqrt{2}\mu_0 i}{\pi b}\cdot a^2 = Mi \Rightarrow M = \frac{2\sqrt{2}\mu_0a^2}{\pi b} = \frac{\mu_0}{4\pi}\frac{8\sqrt{2}a^2}{b}\)"),
  note="The denominator of option (4) is printed as a (giving a²/a); it is typed here as b to agree with the working and the answer key.")

q(20, "Units and Measurement",
  p(r"Which of the following equations is dimensionally incorrect?",
    r"Where t = time, h = height, s = surface tension, \(\theta\) = angle, \(\rho\) = density, a, r = radius, g = acceleration due to gravity, v = volume, p = pressure, W = work done, \(\Gamma\) = torque, \(\epsilon\) = permittivity, E = electric field, J = current density, L = length."),
  opts(r"\(J = \epsilon\frac{\partial E}{\partial t}\)", r"\(v = \frac{\pi pa^4}{8\eta L}\)", r"\(h = \frac{2s\cos\theta}{\rho rg}\)", r"\(W = \Gamma\theta\)"),
  ["B"],
  None)

at(12)

q(21, "Electromagnetic Waves",
  p("If the sum of the heights of transmitting and receiving antennas in the line of sight of communication is fixed at 160 m, then the maximum range of LOS communication is _____ km",
    "(Take radius of Earth = 6400 km)"),
  [],
  {"value": 64, "tolerance": 0},
  p(r"\(h_r + h_t = 160\) (Given)",
    r"\(LOS = \sqrt{2R}\left(\sqrt{h_r} + \sqrt{h_t}\right)\)",
    r"\(LOS = \sqrt{2R}\left(\sqrt{h_r} + \sqrt{160 - h_r}\right)\)",
    r"\(\frac{dLOS}{dh_r} = 0 = \sqrt{2R}\left(\frac{1}{2\sqrt{h_r}} - \frac{1}{2\sqrt{160 - h_r}}\right) = 0\)",
    r"\(h_r = h_t = 80\) m",
    r"\(LOS = \sqrt{2R}\left(\sqrt{80} + \sqrt{80}\right) = 2\sqrt{2 \times 6400 \times 10^3 \times 80} = 64\) Km"),
  note=NUM_NOTE)

q(22, "Waves",
  p(r"A wire having a linear mass density \(9.0 \times 10^{-4}\) kg/m is stretched between two rigid supports with a tension of 900 N. the wire resonates at a frequency of 500 Hz. The next higher frequency at which the same wire resonates is 550 Hz. The length of the wire is ______ m."),
  [],
  {"value": 10, "tolerance": 0},
  p(r"\(f_n = \frac{nv}{2\ell} = 500\)",
    r"\(f_{n+1} = \frac{(n + 1)v}{2\ell} = 550\)",
    r"\(\frac{n + 1}{n} = \frac{11}{10}\)",
    r"Thus, n = 10",
    r"Thus, \(\ell = \frac{nv}{2f_n}\) \(\left(v = \sqrt{\frac{T}{\mu}}\right)\)",
    r"\(= \frac{10}{2 \times 500} \times \sqrt{\frac{900}{9 \times 10^{-4}}} = 10\) m",
    "Ans. 10.00"),
  note=NUM_NOTE)

at(13)

q(23, "Oscillations",
  p(r"A particles of mass 1 kg is hanging from a spring of force constant 100 Nm<sup>&minus;1</sup>. The mass is pulled slightly downward and released so that it executes free simple harmonic motion with time period T. The time when the kinetic energy and potential energy of the system will become equal, is \(\frac{T}{x}\). The value of x is _______."),
  [],
  {"value": 8, "tolerance": 0},
  p(r"KE = PE",
    r"\(\frac{1}{2}k(A^2 - x^2) = \frac{1}{2}kx^2\)",
    r"\(x^2 = \frac{A^2}{2}\)",
    r"\(x = \pm\frac{A}{\sqrt{2}}\)",
    r"\(y = A\sin\omega t\)",
    r"\(\frac{A}{\sqrt{2}} = A\sin\omega t\)",
    r"\(\sin\frac{\pi}{4} = \sin\omega t\)",
    r"\(\omega t = \frac{\pi}{4}\) ; \(t = \frac{T}{8}\). Thus x = 8"),
  note=NUM_NOTE)

q(24, "Electromagnetic Waves",
  p(r"The electric field in an electromagnetic wave is given by \(E = (50\ \mathrm{NC^{-1}})\sin\omega\left(t - x/c\right)\). The energy contained in a cylinder of volume V is \(5.5 \times 10^{-12}\) J. the value of V is _______ cm<sup>3</sup>. (given \(\epsilon_0 = 8.8 \times 10^{-12}\) C<sup>2</sup>- N<sup>&minus;1</sup> m<sup>&minus;2</sup>)"),
  [],
  {"value": 500, "tolerance": 0},
  p(r"Energy density \(= \frac{1}{2}\epsilon_0E^2\)",
    r"Energy \(= \frac{1}{2}\epsilon_0E^2 \times\) volume",
    r"\(5.5 \times 10^{-12} = \frac{1}{2} \times 8.8 \times 10^{-12} \times 50^2 \times V\)",
    r"V = 500 cm<sup>3</sup>"),
  note=NUM_NOTE)

at(14)

q(25, "Current Electricity",
  p(r"The voltage drop across 15 \(\Omega\) resistance in the given figure will be _______ v.",
    img(25, 14, (430, 185, 765, 400), "a 12 V battery with a 1 ohm resistor feeding two parallel branches between the same two nodes: the upper branch has two parallel 4 ohm resistors, then 2 ohm, then 15 ohm in parallel with 10 ohm; the lower branch has two parallel 8 ohm resistors, then two parallel 12 ohm resistors")),
  [],
  {"value": 6, "tolerance": 0},
  p(img(25, 14, (175, 465, 625, 710), "the circuit redrawn with currents i1 and i2 in the two branches, total current i, nodes a and b across the 15 ohm and 10 ohm pair"),
    "equivalent circuit",
    img(25, 14, (175, 750, 690, 975), "the equivalent circuit: two 10 ohm resistors in parallel, in series with a 1 ohm resistor and the 12 V battery"),
    r"\(i = \frac{12}{6} = 2\) A",
    r"\(i_1 = i_2 = i/2 = 1\) A",
    r"\(V_{15\Omega} = i_1 \times R_{ab} = 1 \times 6 = 6\) V"),
  note=NUM_NOTE)

q(26, "Laws of Motion",
  p(r"A car is moving on a plane inclined at 30&deg; to be horizontal with an acceleration of 10 ms<sup>&minus;2</sup> parallel to the plane upward. A bob is suspended by a string from the roof of of car. The angle in degrees which the string makes with the vertical is_____________.",
    r"(Given = 10 ms<sup>&minus;2</sup>)"),
  [],
  {"value": 30, "tolerance": 0},
  p(img(26, 15, (185, 155, 450, 315), "a car on a plane inclined at 30 degrees to the horizontal, accelerating up the plane at 10 m/s squared, with a bob hanging by a string from its roof"),
    img(26, 15, (185, 326, 330, 515), "the bob with the string at angle theta to the vertical, the pseudo acceleration a = 10 directed down the incline at 60 degrees to g = 10, and the string angle theta = 30 degrees")),
  note=NUM_NOTE + " The solution is only a figure, so no written working is typed.")

at(15)

q(27, "Current Electricity",
  p(r"A square shaped wire with resistance of each side 3 \(\Omega\) is bent to form a complete circle. The resistance between two diametrically opposite points of the circle in unit of \(\Omega\) will be___________."),
  [],
  {"value": 3, "tolerance": 0},
  p(img(27, 15, (165, 705, 1010, 935), "a square of four 3 ohm sides with A and B at opposite corners, redrawn as a circle with A and B at the ends of a diameter and a 6 ohm resistor on each semicircle, which is two 6 ohm resistors in parallel between A and B"),
    r"Two \(6\ \Omega\) in parallel: \(R_{AB} = 3\ \Omega\)"),
  note=NUM_NOTE)

q(28, "Electrostatic Potential and Capacitance",
  p(r"A capacitor of 50 \(\mu\)F is connected in a circuit as shown in figure. The charge on the upper plate of the capacitor is ____\(\mu\)C.",
    img(28, 15, (445, 1060, 745, 1295), "a 6 V battery in series with three 2 kilo-ohm resistors, with a 50 microfarad capacitor connected across the lowest resistor, and the bottom of the circuit earthed")),
  [],
  {"value": 100, "tolerance": 0},
  p(r"At steady state current through branch of capacitor is zero. Potential difference across capacitor is 2V.",
    r"So, \(q = 50 \times 2 = 100\ \mu\)C",
    img(28, 16, (175, 170, 365, 370), "the series circuit of the 6 V battery and three resistors with current i, and points A and B across the lowest resistor"),
    r"\(i = \frac{6}{(2 + 2 + 2) \times 10^3} = 1 \times 10^{-3}\) Amp",
    r"\(V_{A,B}\) = potential across 50 \(\mu\)F",
    r"\(V_{A,B} = i \times 2 \times 10^3 = 1 \times 10^{-3} \times 2 \times 10^3 = 2\) volt",
    r"Charge on 50 \(\mu\)F",
    r"\(q = CV = 50 \times 10^{-6} \times 2 \Rightarrow 100 \times 10^{-6}\) C \(= 100\ \mu\)C"),
  key="Verified on review (printed key: 10; the printed working gives 100)",
  note=NUM_NOTE + " The printed key 10 is a slip: in steady state no current flows into the capacitor, i = 6/6000 = 1 mA, and the capacitor is across the lowest 2 kilo-ohm resistor, so V = 2 V and q = 50 x 2 = 100 microcoulomb (upper plate positive), as the printed working shows.")

q(29, "Mechanical Properties of Fluids",
  p(r"When a rubber ball is taken to a depth of _________ m in deep sea, its volume decrease by 0.5%. (The bulk modulus of rubber \(= 9.8 \times 10^8\) Nm<sup>&minus;2</sup>, Density of sea water \(= 10^3\) kgm<sup>&minus;3</sup>, g = 9.8 m/s<sup>2</sup>)"),
  [],
  {"value": 500, "tolerance": 0},
  p(r"\(\frac{-dv}{v} = \frac{0.5}{100} = 0.005\)",
    r"\(B = \frac{-dP}{\frac{dv}{v}} = \frac{\rho g h}{\frac{-dv}{v}}\)",
    r"\(9.8 \times 10^8 = \frac{10^3 \times 9.8 \times d}{5 \times 10^{-3}} \Rightarrow d = 500\) m"),
  note=NUM_NOTE)

at(16)

q(30, "Work, Energy and Power",
  p(r"A block moving horizontally on a smooth surface with a speed of 40 ms<sup>&minus;1</sup> splits into two equal parts. If one of the parts moves at 60 ms<sup>-1</sup> in the same direction, them the fractional change in the kinetic energy will be x : 4 where x = __________"),
  [],
  {"value": 1, "tolerance": 0},
  p(img(30, 16, (170, 1075, 640, 1170), "a block of mass 2m moving at 40 m/s initially, and finally two blocks of mass m moving at speeds V and 60 m/s in the same direction"),
    r"\(2m \times 40 = 60 \times m + mV\)",
    r"\(V = 20\) m/s",
    r"Now \(\Delta KE = KE_f - KE_i = \frac{1}{2}m \times (20)^2 + \frac{1}{2}m \times (60)^2 - \frac{1}{2}2m \times (40)^2\)",
    r"\(\Delta KE = \frac{1}{2}m(800) \Rightarrow KE_i = \frac{1}{2}2m \times (40)^2 = \frac{1}{2}m \times 3200\)",
    r"Fractional change \(= \frac{\Delta KE}{KE_i} = \frac{1}{4}\)"),
  note=NUM_NOTE)

paper.save()
