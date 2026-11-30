"""9 Jan 2019 Shift 2, Physics (Q1-Q30), from Career Point's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2019-01-09-s2-phy")
q, img, at = paper.q, paper.img, paper.at

at(1)

q(1, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p(r"In a communication system operating at wavelength 800 nm, only one percent of source frequency is available as signal bandwidth. The number of channels accommodated for transmitting TV signals of band width 6 MHz are (Take velocity of light \(c = 3 \times 10^8\) m/s, \(h = 6.6 \times 10^{-34}\) J-s)"),
  opts(r"\(3.75 \times 10^6\)", r"\(4.87 \times 10^5\)", r"\(6.25 \times 10^5\)", r"\(3.86 \times 10^6\)"),
  ["C"],
  p(r"No. of channels \(= \frac{f}{B.W}\)",
    r"\(n = \frac{\frac{3 \times 10^8}{800 \times 10^{-9}} \times \frac{1}{100}}{6 \times 10^6}\)",
    r"\(n = \frac{3 \times 10^{17}}{8 \times 6 \times 10^6 \times 10^4} = \frac{10}{2 \times 8} = \frac{100}{16} \times 10^5\)",
    r"\(= 6.25 \times 10^5\)"))

q(2, "Dual Nature of Radiation and Matter",
  p(r"The magnetic field associated with a light wave is given, at the origin, by \(B = B_0\,[\sin(3.14 \times 10^7)ct + \sin(6.28 \times 10^7)ct]\).",
    r"If this light falls on a silver plate having a work function of 4.7 eV, what will be the maximum kinetic energy of the photo electrons? (\(c = 3 \times 10^8\) ms\(^{-1}\), \(h = 6.6 \times 10^{-34}\) J-s)"),
  opts("6.82 eV", "8.52 eV", "12.5 eV", "7.72 eV"),
  ["D"],
  p(r"\(B = B_0\,[\sin(3.14 \times 10^7)ct + \sin(6.28 \times 10^7)ct]\)",
    r"\(\phi = 4.7\) eV",
    r"\(K_{max} = \frac{hc}{\lambda} - \phi = hf - \phi\)",
    r"\(= \frac{6.6 \times 10^{-34} \times 10^7 c}{1.6 \times 10^{-19}} - \phi\)",
    r"\(K_{max} = \frac{6.6 \times 10^{-27} \times 3 \times 10^8}{1.6 \times 10^{-19}} - 4.7\) eV",
    r"\(= \frac{19.8}{1.6} - 4.7\)",
    r"\(= 12.375 - 4.70 = 7.675 \approx 7.7\) eV"),
  key="Verified on review (printed key: option 4)",
  note="The higher frequency is f = 10^7 c = 3 x 10^15 Hz, so hf = 6.6e-34 x 3e15 J = 12.375 eV and K = 7.675 eV, closest to 7.72 eV, option (4) (7.73 with h = 6.63e-34). The printed working slipped to 19.6/1.6 = 12.25 (giving 7.55); it is corrected to 19.8/1.6 = 12.375.")

at(2)

q(3, "Mechanical Properties of Fluids",
  p(r"The top of a water tank is open to air and its water level maintained. It is giving out 0.74 m\(^3\) water per minute through a circular opening of 2 cm radius in its wall. The depth of the centre of the opening from the level of water in the tank is close to :"),
  opts("6.0 m", "9.6 m", "2.9 m", "4.8 m"),
  ["D"],
  p(img(3, 2, (183, 228, 415, 345), "a water tank open at the top with its water level marked by dashed lines; an arrow on the right marks the depth h"),
    r"\(r = 2\) cm",
    r"\(a = \pi(2 \times 10^{-2})^2 = \pi \times 4 \times 10^{-4}\) m\(^2\)",
    r"\(\because A \gg a\)",
    r"\(\Rightarrow V = \sqrt{2gh}\)",
    r"Volume flow rate \(= Av = 0.74\) m\(^3\)/min \(= \frac{0.74}{60}\) m\(^3\)/sec",
    r"\(4\pi \times 10^{-4}\,v = \frac{0.74}{60}\)",
    r"\(v = \frac{0.74}{4\pi \times 10^{-4} \times 60} = \frac{0.74 \times 10^4}{4 \times 3.14 \times 60}\)",
    r"\(v = \frac{7400}{12.56 \times 60} = \sqrt{2gh}\)",
    r"\(\frac{740}{75.36} = \sqrt{2gh}\)",
    r"\(h \approx 4.8\) m"))

q(4, "Oscillations",
  p(r"A rod of mass 'M' and length '2L' is suspended at its middle by a wire. It exhibits torsional oscillations; If two masses each of 'm' are attached at distance 'L/2' from its centre on both sides, it reduces the oscillation frequency by 20%. The value of ratio m/M is close to :"),
  opts("0.37", "0.57", "0.77", "0.17"),
  ["A"],
  p(img(4, 2, (175, 945, 375, 1085), "a rod of mass M and length 2L hung horizontally from its middle by a vertical wire"),
    r"\(T = 2\pi\sqrt{\frac{I}{C}}\)",
    img(4, 2, (170, 1160, 375, 1300), "the same rod with two masses m, each at a distance L/2 on either side of the wire"),
    r"\(T' = 2\pi\sqrt{\frac{I'}{C}}\)",
    r"\(\frac{T}{T'} = \sqrt{\frac{I}{I'}} = \frac{f'}{f} = \frac{0.8f}{f} = 0.8\)",
    r"\(\frac{I}{I'} = 0.64\)",
    r"\(\frac{M(2L)^2}{12} = 0.64\left[\frac{M(2L)^2}{12} + 2m\left(\frac{L}{2}\right)^2\right]\)",
    r"\(\frac{ML^2}{3 \times 0.64} = \frac{ML^2}{3} + \frac{mL^2}{2}\)",
    r"\(\frac{M}{1.92} - \frac{M}{3} = \frac{m}{2}\)",
    r"\(\frac{1.08}{3 \times 1.92}M = \frac{m}{2}\)",
    r"\(\Rightarrow \frac{m}{M} = \frac{1.08 \times 2}{3 \times 1.92} = \frac{2.16}{5.76} \approx 0.37\)"))

at(3)

q(5, "Electrostatic Potential and Capacitance",
  p(r"A parallel plate capacitor with square plates is filled with four dielectrics of dielectric constants \(K_1, K_2, K_3, K_4\) arranged as shown in the figure. The effective dielectric constant K will be :",
    img(5, 3, (500, 720, 730, 930), "a parallel plate capacitor seen edge-on, plate separation d split into two halves d/2 each, and plate length split into two halves L/2 each; the four regions are K1 and K2 on the upper half, K3 and K4 on the lower half, with K1, K3 in the first d/2 and K2, K4 in the second d/2")),
  opts(r"\(K = \frac{(K_1 + K_2)(K_2 + K_4)}{K_1 + K_2 + K_3 + K_4}\)",
       r"\(K = \frac{(K_1 + K_2)(K_2 + K_4)}{2(K_1 + K_2 + K_3 + K_4)}\)",
       r"\(K = \frac{(K_1 + K_2)(K_3 + K_4)}{K_1 + K_2 + K_3 + K_4}\)",
       r"\(K = \frac{(K_1 + K_4)(K_2 + K_3)}{2(K_1 + K_2 + K_3 + K_4)}\)"),
  ["A", "B", "C", "D"],
  p(img(5, 3, (180, 1120, 680, 1335), "the capacitor with dielectrics k1, k2 (top) and k3, k4 (bottom), each region of width d/2 and height L/2, redrawn as an equivalent circuit-style diagram with four capacitors C1, C2 (top) and C3, C4 (bottom)"),
    r"\(C_{eq.} = \frac{C_1C_2}{C_1 + C_2} + \frac{C_3C_4}{C_3 + C_4}\)",
    r"\(C_1 = \frac{k_1 \in_0 A/2}{d/2} = \frac{k_1 \in_0 A}{d}\)",
    r"Similarly \(C_2 = \frac{k_2 \in_0 A}{d}\), \(C_3 = \frac{k_3 \in_0 A}{d}\), \(C_4 = \frac{k_4 \in_0 A}{d}\)",
    r"\(C_{eq.} = \frac{k_{eq.}A}{d}\)",
    r"\(C_{eq.} = \frac{\frac{k_1 \in_0 A}{d} \cdot \frac{k_2 \in_0 A}{d}}{\frac{k_1 \in_0 A}{d} + \frac{k_2 \in_0 A}{d}} + \frac{\frac{k_3 \in_0 A}{d} \cdot \frac{k_4 \in_0 A}{d}}{\frac{k_3 \in_0 A}{d} + \frac{k_4 \in_0 A}{d}}\)",
    r"\(C_{eq.} = \frac{k_1k_2}{k_1 + k_2}\frac{\in_0 A}{d} + \frac{k_3k_4}{k_3 + k_4}\frac{\in_0 A}{d}\)",
    r"Now, \(k_{eq.} = \frac{k_1k_2}{k_1 + k_2} + \frac{k_3k_4}{k_3 + k_4}\)"),
  status="BONUS",
  key="Career Point answer key (Bonus: the source's own solution finds an expression that matches none of the options)",
  note="The source marks the answer as Bonus; its solution gets k_eq = k1k2/(k1+k2) + k3k4/(k3+k4), which matches none of the options. Recorded as BONUS with all four options accepted.")

at(4)

q(6, "Current Electricity",
  p("A carbon resistance has a following colour code. What is the value of the resistance?",
    img(6, 4, (425, 737, 800, 830), "a carbon resistor with four colour bands labelled G, O, Y from the left and a golden band at the right end")),
  opts(r"\(5.3\ \text{M}\Omega \pm 5\%\)", r"\(530\ \text{k}\Omega \pm 5\%\)", r"\(64\ \text{k}\Omega \pm 10\%\)", r"\(6.4\ \text{M}\Omega \pm 5\%\)"),
  ["B"],
  p("From colour coding table :-",
    r"\(R = 53 \times 10^4\ \Omega \pm 5\%\)"))

q(7, "Alternating Current",
  p(r"A series AC circuit containing an inductor (20 mH), a capacitor (120 \(\mu\)F) and a resistor (60 \(\Omega\)) is driven by an AC source of 24 V/50 Hz. The energy dissipated in the circuit in 60 s is :"),
  opts(r"\(5.65 \times 10^2\) J", r"\(2.26 \times 10^3\) J", r"\(5.17 \times 10^2\) J", r"\(3.39 \times 10^3\) J"),
  ["C"],
  p(img(7, 4, (185, 1050, 535, 1250), "a series circuit of a 20 mH inductor, a 120 microfarad capacitor and a 60 ohm resistor connected to a 24 V, 50 Hz AC source"),
    r"\(X_L = 100\pi \times 20 \times 10^{-3}\)",
    r"\(X_L = 2\pi = 6.28\ \Omega\)",
    r"\(X_C = \frac{1}{100\pi \times 120 \times 10^{-6}} = \frac{250}{3\pi}\)",
    r"\(X_C = \frac{10^6}{12000\pi} = \frac{10^3}{12\pi}\)",
    r"\(|X_L - X_C| = 20.25\)",
    r"\(Z = \sqrt{R^2 + (X_L - X_C)^2}\)",
    r"Energy \(= I_{rms}^2\,R \times t\)",
    r"\(= 5.17 \times 10^2\) J"))

at(5)

q(8, "Work, Energy and Power",
  p(r"A force acts on a 2 kg object so that its position is given as a function of time as \(x = 3t^2 + 5\). What is the work done by this force in first 5 seconds?"),
  opts("950 J", "900 J", "875 J", "850 J"),
  ["B"],
  p(r"\(x = 3t^2 + 5\)",
    r"\(V = \frac{dx}{dt} = 6t\)",
    r"at \(t = 0\), \(u = 0\)",
    r"at \(t = 5\), \(v = 30\) m/s",
    r"\(W = \Delta K = \frac{1}{2} \times 2\,(30)^2 = 900\) J",
    "Option (2) is correct."))

q(9, "Moving Charges and Magnetism",
  p(r"One of the two identical conducting wires of length L is bent in the form of a circular loop and the other one into a circular coil of N identical turns. If the same current is passed in both, the ratio of the magnetic field at the central of the loop \((B_L)\), i.e. \(\frac{B_L}{B_C}\) will be :"),
  opts(r"\(\frac{1}{N}\)", r"\(N\)", r"\(N^2\)", r"\(\frac{1}{N^2}\)"),
  ["D"],
  p(img(9, 5, (180, 900, 325, 1035), "a single circular loop of radius R with its centre marked and the radius drawn"),
    img(9, 5, (545, 900, 690, 1035), "a circular coil of radius r with its centre marked and the radius drawn"),
    r"\(2\pi R = L\), so \(R = \frac{L}{2\pi}\)",
    r"\(B_L = \frac{\mu_0 I \cdot 2\pi}{2 \cdot L}\)",
    r"\(N\,2\pi r = L\), so \(r = \frac{L}{N \cdot 2\pi}\)",
    r"\(B_C = \frac{\mu_0 \cdot N I N 2\pi}{2 \cdot L}\)",
    r"\(\frac{B_L}{B_C} = \frac{\frac{\mu_0 I 2\pi}{2L}}{\frac{\mu_0 N^2 I \cdot 2\pi}{2L}} = \frac{1}{N^2}\)",
    "Option (4) is correct."))

at(6)

q(10, "Wave Optics",
  p(r"In a young's double slit experiment, the slits are placed 0.320 mm apart. Light of wavelength \(\lambda = 500\) nm is incident on the slits. The total number of bright fringes that are observed in the angular range \(-30^\circ \le \theta \le 30^\circ\) is :"),
  opts("640", "641", "320", "321"),
  ["B"],
  p(r"\(d \sin\theta = n\lambda\)",
    r"\(0.320 \times 10^{-3} \cdot \sin 30^\circ = n \cdot 500 \times 10^{-9}\)",
    r"\(n = \frac{320 \times 10^{-6}}{500 \times 10^{-9}} \times \frac{1}{2} = \frac{16}{50} \times 1000 = 320\)",
    r"So, total no. of bright fringes \(= 2 \cdot (320) + 1 = 641\)"))

q(11, "Thermodynamics",
  p(r"Two Carnot engines A and B are operated in series. The first one, A, receives heat at \(T_1\) (= 600 K) and rejects to a reservoir at temperature \(T_2\). The second engine B receives heat rejected by the first engine and, in turn, rejects to a heat reservoir at \(T_3\) (= 400 K). Calculate the temperature \(T_2\) if the work outputs of the engines are equal :"),
  opts("500 K", "300 K", "600 K", "400 K"),
  ["A"],
  p(r"\(W = Q_1 - Q_2\)",
    r"\(W = Q_2 - Q_3\)",
    r"\(Q_1 - Q_2 = Q_2 - Q_3\)",
    r"\(T_1 - T' = T' - T_3\)",
    r"\(2T' = T_1 + T_3\)",
    r"\(T' = \frac{T_1 + T_3}{2} = 500\) K"),
  note="The printed working has typos (\"T1 - T' = T' - T^3\", \"2T' = T1 - T3\"); the intended steps are written out.")

q(12, "Nuclei",
  p(r"At a given instant, say t = 0, two radioactive substances A and B have equal activities. The ratio \(\frac{R_B}{R_A}\) of their activities after time t itself decays with time t as \(e^{-3t}\). If the half-life of A is \(\ln 2\), the half-life of B is -"),
  opts(r"\(\frac{\ln 2}{4}\)", r"\(4\ln 2\)", r"\(2\ln 2\)", r"\(\frac{\ln 2}{2}\)"),
  ["A"],
  p(r"\(\because A = \lambda N\)",
    r"\(\frac{R_B}{R_A} = \frac{A_0 e^{-\lambda_B t}}{A_0 e^{-\lambda_A t}} = e^{-3t}\)",
    r"\(e^{-(\lambda_B - \lambda_A)t} = e^{-3t}\)",
    r"\(\Rightarrow \lambda_B - \lambda_A = 3\)",
    r"\(\because \lambda_A = 1\)",
    r"\(\Rightarrow \lambda_B = 4\)",
    r"\((T_{1/2})_A = \ln 2 = \frac{\ln 2}{\lambda_A}\)",
    r"\(\Rightarrow (T_{1/2})_B = \frac{\ln 2}{\lambda_B} = \frac{\ln 2}{4}\)"))

at(7)

q(13, "Ray Optics and Optical Instruments",
  p(r"Two plane mirrors are inclined to each other such that a ray of light incident on the first mirror (\(M_1\)) and parallel to the second mirror (\(M_2\)) is finally reflected from the second mirror (\(M_2\)) parallel to the first mirror (\(M_1\)). The angle between the two mirrors will be :"),
  opts(r"\(60^\circ\)", r"\(75^\circ\)", r"\(45^\circ\)", r"\(90^\circ\)"),
  ["A"],
  p(img(13, 7, (185, 262, 510, 445), "two plane mirrors M1 (horizontal) and M2 (inclined) meeting at angle theta; a horizontal ray parallel to M1 ... the ray incident parallel to M2 strikes M1 at angle theta, reflects to M2 and leaves parallel to M1; the angles theta and 2 theta are marked"),
    r"\(2\theta + \theta = 180\)",
    r"\(\theta = 60^\circ\)",
    "Option (1)"))

q(14, "Current Electricity",
  p(r"In the given circuit the internal resistance of the 18 V cell is negligible. If \(R_1 = 400\ \Omega\), \(R_3 = 100\ \Omega\) and \(R_4 = 500\ \Omega\) and the reading of an ideal voltmeter across \(R_4\) is 5 V, then the value of \(R_2\) will be :",
    img(14, 7, (500, 655, 725, 830), "a circuit with an 18 V cell, resistor R1 in series with the parallel combination of R2 and the series pair R3, R4")),
  opts(r"\(550\ \Omega\)", r"\(450\ \Omega\)", r"\(230\ \Omega\)", r"\(300\ \Omega\)"),
  ["D"],
  p(img(14, 7, (185, 900, 480, 1110), "the same circuit with values filled in: 18 V cell, 400 ohm resistor, R2, and 100 ohm and 50 ohm resistors in series across R2"),
    r"\(V_{R_4} = 5\) Volt",
    r"\(IR_4 = 5\) or \(I = \frac{5}{500} = \frac{1}{100}\) Amp.",
    r"\(\Rightarrow V_{R_2} = \frac{1}{100}(100 + 500) = 6\) volt.",
    r"So, V across \(400\ \Omega\) will be \(18 - 6 = 12\) volt",
    r"\(\Rightarrow\) Total current \(= \frac{12}{400}\) Amp.",
    r"\(\Rightarrow\) I across \(R_2 = \frac{12}{400} - \frac{1}{100} = \frac{8}{400}\) Amp.",
    r"Now, \(\frac{8}{400}R_2 = 6\)",
    r"So, \(R_2 = 300\ \Omega\)."),
  note="The printed working shows R4 as 50 ohm in the figure while the question gives 500 ohm; the working itself uses 500 ohm (100 + 500) and is kept as printed.")

at(8)

q(15, "Electric Charges and Fields",
  p(r"Charge is distributed within a sphere of radius R with a volume charge density \(\rho(r) = \frac{A}{r^2}e^{-2r/a}\), where A and a are constants. If Q is the total charge of this charge distribution, the radius R is :"),
  opts(r"\(\frac{a}{2}\log\left(1 - \frac{Q}{2\pi aA}\right)\)",
       r"\(\frac{a}{2}\log\left(1 - \frac{1}{\frac{Q}{2\pi aA}}\right)\)",
       r"\(a\log\left(\frac{1}{1 - \frac{Q}{2\pi aA}}\right)\)",
       r"\(a\log\left(1 - \frac{Q}{2\pi aA}\right)\)"),
  ["B"],
  p(r"\(\int \rho(r)\,4\pi r^2\,dr = Q\)",
    r"\(\Rightarrow \int_0^R \frac{A}{r^2}e^{-2r/a}\,4\pi r^2\,dr = Q\)",
    r"\(\frac{4\pi A\left[e^{-2r/a}\right]_0^R}{\left[\frac{-2}{a}\right]} = Q\)",
    r"\(2a\pi A\left[1 - e^{-2R/a}\right] = Q\)",
    r"\(R = \frac{a}{2}\ln\left[\frac{2\pi aA}{2\pi aA - Q}\right] = \frac{a}{2}\ln\left(1 - \frac{1}{\frac{Q}{2\pi aA}}\right)\)",
    "Option (2)"),
  note="The printed final step \\(\\frac{a}{2}\\ln\\left(1 - \\frac{1}{Q/2\\pi aA}\\right)\\) (and option 2) is not algebraically equal to \\(\\frac{a}{2}\\ln\\frac{2\\pi aA}{2\\pi aA - Q}\\); it is printed that way in the source and kept as printed.")

q(16, "Units and Measurement",
  p(r"Expression for time in terms of G (universal gravitational constant), h (Planck constant) and c (speed of light) is proportional to :"),
  opts(r"\(\sqrt{\frac{Gh}{c^5}}\)", r"\(\sqrt{\frac{hc^5}{G}}\)", r"\(\sqrt{\frac{Gh}{c^3}}\)", r"\(\sqrt{\frac{c^3}{Gh}}\)"),
  ["A"],
  p(r"\(T = kG^ah^bc^c\)",
    r"\([T] = [M^{-1}L^3T^{-2}]^a\,[ML^2T^{-1}]^b\,[LT^{-1}]^c\)",
    r"\(= M^{-a+b}\,L^{3a+2b+c}\,T^{-2a-b-c}\)",
    r"\(-a + b = 0\)",
    r"\(\Rightarrow a = b\) ...(1)",
    r"\(3a + 2b + c = 0\) ...(2)",
    r"\(-2a - b - c = 1\) ...(3)",
    r"\(a + b = 1\)",
    r"\(a = b = \frac{1}{2}\)",
    r"\(c = -2 \times \frac{1}{2} - \frac{1}{2} - 1 = -\frac{5}{2}\)",
    r"\(T \propto \frac{G^{1/2}h^{1/2}}{c^{5/2}} = \sqrt{\frac{Gh}{c^5}}\)",
    "Option (1)"))

at(9)

q(17, "Motion in a Straight Line",
  p(r"In a car race on straight road, car A takes a time t less than car B at the finish and passes finishing point with a speed 'v' more than that of car B. Both the cars start from rest and travel with constant acceleration \(a_1\) and \(a_2\) respectively. Then 'v' is equal to :"),
  opts(r"\(\sqrt{a_1a_2}\,t\)", r"\(\frac{2a_1a_2}{a_1 + a_2}\,t\)", r"\(\frac{a_1 + a_2}{2}\,t\)", r"\(\sqrt{2a_1a_2}\,t\)"),
  ["A"],
  p(r"\(S = \frac{1}{2}a_1t_0^2 = \frac{1}{2}a_2(t_0 + t)^2\)",
    r"\(V = \left(\sqrt{a_1} - \sqrt{a_2}\right) \times \sqrt{2S}\)",
    r"\(\left(\frac{1}{\sqrt{a_2}} - \frac{1}{\sqrt{a_1}}\right) \times \sqrt{2S} = t\)",
    r"\(\sqrt{2S} = \frac{\sqrt{a_1}\sqrt{a_2}\,t}{\sqrt{a_1} - \sqrt{a_2}}\)",
    r"\(\frac{V}{\sqrt{a_1} - \sqrt{a_2}} = \frac{\sqrt{a_1}\sqrt{a_2}\,t}{\left(\sqrt{a_1} - \sqrt{a_2}\right)}\)",
    r"\(V = \sqrt{a_1a_2}\,t\)"))

q(18, "Laws of Motion",
  p(r"A mass of 10 kg is suspended vertically by a rope from the roof. When a horizontal force is applied on the rope at some point, the rope deviated at an angle of \(45^\circ\) at the roof point. If the suspended mass is at equilibrium, the magnitude of the force applied is (\(g = 10\ \text{ms}^{-2}\))"),
  opts("100 N", "70 N", "140 N", "200 N"),
  ["A"],
  p(img(18, 10, (185, 105, 400, 335), "a rope inclined at 45 degrees to the vertical dashed line at the roof point, with the horizontal force f pulling left and the weight Mg pulling down at the point of application"),
    r"\(\frac{f}{\sin(180^\circ - 45^\circ)} = \frac{Mg}{\sin(90^\circ + 45^\circ)}\)",
    r"\(\frac{f}{\sin 45^\circ} = \frac{Mg}{\cos 45^\circ}\)",
    r"\(\Rightarrow f = Mg = 10g = 100\) N"))

at(10)

q(19, "Experimental Skills",
  p(r"The pitch and the number of divisions, on the circular scale, for a given screw gauge are 0.5 mm and 100 respectively. When the screw gauge is fully tightened without any object, the zero of its circular scale lies 3 divisions below the mean line.",
    "The readings of the main scale and the circular scale, for a thin sheet, are 5.5 mm and 48 respectively, the thickness of this sheet is :"),
  opts("5.725 mm", "5.950 mm", "5.755 mm", "5.740 mm"),
  ["C"],
  p(r"Least count \(= \frac{0.5}{100}\) mm",
    r"Actual value \(= 5.5\) mm \(+ (48 + 3)\,10^{-3}\) mm",
    r"\(= 5.755\) mm"))

q(20, "Alternating Current",
  p(r"A power transmission line feeds input power at 2300 V to a step down transformer with its primary windings having 4000 turns. The output power is delivered at 230 V by the transformer. If the current in the primary of the transformer is 5A and its efficiency is 90%, the output current would be :"),
  opts("45 A", "35 A", "25 A", "50 A"),
  ["A"],
  p(r"\(V_{in} = 2300\) volt, \(I_{in} = 5\) A",
    r"\(N_1 = 4000\)",
    r"\(V_0 = 230\) V",
    r"\((2300 \times 5) \times \frac{90}{100} = (230) \times I\)",
    r"\(I = \frac{50 \times 90}{100} = 45\) A"))

at(11)

q(21, "Kinetic Theory",
  p(r"A 15 g mass of nitrogen gas is enclosed in a vessel at a temperature \(27^\circ\)C. Amount of heat transferred to the gas, so that rms velocity of molecules is doubled, is about : [Take R = 8.3 J/K mole]"),
  opts("10 kJ", "0.9 kJ", "14 kJ", "6 kJ"),
  ["A"],
  p("To double the rms speed, temp is increased to 4 times",
    r"\(T_1 = 300\) K",
    r"\(T_2 = 300 \times 4 = 1200\) K",
    r"\(\Delta T = 1200 - 300 = 900\) K",
    r"\(Q = nC_v\Delta T = \frac{15}{28} \times \frac{5}{2} \times R \times 900\)",
    r"\(Q = 10\) kJ"))

q(22, "Motion in a Plane",
  p("The position co-ordinates of a particle moving in a 3-D coordinate system is given by",
    r"\(x = a\cos\omega t\)",
    r"\(y = a\sin\omega t\)",
    r"and \(z = a\omega t\)",
    "The speed of the particle is :"),
  opts(r"\(a\omega\)", r"\(\sqrt{3}\,a\omega\)", r"\(\sqrt{2}\,a\omega\)", r"\(2a\omega\)"),
  ["C"],
  p(r"\(V_x = a\omega\sin\omega t\)",
    r"\(V_y = a\omega\cos\omega t\)",
    r"\(V_z = a\omega\)",
    r"\(|V| = \sqrt{V_x^2 + V_y^2 + V_z^2}\)",
    r"\(= \sqrt{a^2\omega^2\sin^2\omega t + a^2\omega^2\cos^2\omega t + a^2\omega^2}\)",
    r"\(|V| = \sqrt{2}\,a\omega\)"))

q(23, "Oscillations",
  p(r"A particle is executing simple harmonic motion (SHM) of amplitude A, along the x-axis, about x = 0. When its potential Energy (PE) equals kinetic energy (KE), the position of the particle will be :"),
  opts(r"\(\frac{A}{2\sqrt{2}}\)", r"\(\frac{A}{\sqrt{2}}\)", r"\(\frac{A}{2}\)", r"\(A\)"),
  ["B"],
  p(r"KE = PE",
    r"\(\frac{1}{2}k(A^2 - x^2) = \frac{1}{2}kx^2\)",
    r"\(A^2 = 2x^2\)",
    r"\(x = \frac{A}{\sqrt{2}}\)"))

at(12)

q(24, "Gravitation",
  p(r"The energy required to take a satellite to a height 'h' above Earth surface (radius of Earth \(= 6.4 \times 10^3\) km) is \(E_1\) and kinetic energy required for the satellite to be in a circular orbit at this height is \(E_2\). The value of h for which \(E_1\) and \(E_2\) are equal, is :"),
  opts(r"\(3.2 \times 10^3\) km", r"\(1.6 \times 10^3\) km", r"\(1.28 \times 10^4\) km", r"\(6.4 \times 10^3\) km"),
  ["A"],
  p(r"\(E_2 = \frac{GMm}{2(R + h)}\)",
    r"\(E_1 = \frac{GMm}{R} - \frac{GMm}{(R + h)}\)",
    r"\(\frac{GMm}{2(R + h)} = GMm\left[\frac{1}{R} - \frac{1}{R + h}\right]\)",
    r"\(\frac{1}{2(R + h)} = \frac{R + h - R}{R(R + h)}\)",
    r"\(h = \frac{R}{2} = \frac{6.4 \times 10^3}{2} = 3.2 \times 10^3\) km"))

q(25, "Waves",
  p(r"A musician using an open flute of length 50 cm produces second harmonic sound waves. A person runs towards the musician from another end of a hall at a speed of 10 km/h. If the wave speed is 330 m/s, the frequency heard by the running person shall be close to :"),
  opts("753 Hz", "666 Hz", "500 Hz", "333 Hz"),
  ["B"],
  p(r"Frequency of sound source \(= \frac{2V}{2L} = \frac{330}{50 \times 10^{-2}} = 660\) Hz",
    r"Speed of observer \(= \frac{10 \times 5}{18}\) m/s",
    r"Apparent frequency \(= 660\left(\frac{330 + \frac{50}{18}}{330}\right)\)",
    r"\(= 2\left[330 + \frac{50}{18}\right] = 666\) Hz"))

q(26, "Moving Charges and Magnetism",
  p(r"A particle having the same charge as of electron moves in a circular path of radius 0.5 cm under the influence of a magnetic field of 0.5 T. If an electric field of 100 V/m makes it to move in a straight path, then the mass of the particle is (Given charge of electron \(= 1.6 \times 10^{-19}\) C)"),
  opts(r"\(1.6 \times 10^{-19}\) kg", r"\(1.6 \times 10^{-27}\) kg", r"\(9.1 \times 10^{-31}\) kg", r"\(2.0 \times 10^{-24}\) kg"),
  ["D"],
  p(r"\(R = \frac{mV}{qB}\)",
    r"\((qVB) = qE\)",
    r"\(V = \frac{E}{B}\)",
    r"\(R = \frac{mE}{qB^2}\)",
    r"\(m = \frac{qRB^2}{E} = \frac{1.6 \times 10^{-19} \times 0.5 \times 10^{-2} \times 0.25}{100}\)",
    r"\(= 2 \times 10^{-24}\) kg"))

at(13)

q(27, "System of Particles and Rotational Motion",
  p(r"A rod of length 50 cm is pivoted at one end. It is raised such that if makes an angle of \(30^\circ\) from the horizontal as shown and released from rest. Its angular speed when it passes through the horizontal (in rad s\(^{-1}\)) will be (\(g = 10\ \text{ms}^{-2}\))",
    img(27, 13, (450, 468, 785, 692), "a rod pivoted at one end, raised at 30 degrees above a horizontal line through the pivot")),
  opts(r"\(\sqrt{\frac{30}{2}}\)", r"\(\frac{\sqrt{20}}{3}\)", r"\(\frac{\sqrt{30}}{2}\)", r"\(\sqrt{30}\)"),
  ["D"],
  p(img(27, 13, (185, 794, 480, 990), "the rod of length 50 cm pivoted at its lower end, inclined at 30 degrees to the horizontal"),
    r"\(mg\frac{L}{2}\sin 30^\circ = \frac{1}{2}I\omega^2\)",
    r"\(\frac{mgL}{4} = \frac{1}{2} \times \frac{1}{3}mL^2\omega^2\)",
    r"\(\omega^2 = \frac{3g}{2L}\)",
    r"\(\omega = \sqrt{30}\) rad/s"))

q(28, "Electromagnetic Waves",
  p(r"The energy associated with electric field is (\(U_E\)) and with magnetic field is (\(U_B\)) for an electromagnetic wave in free space. Then :"),
  opts(r"\(U_E \lt U_B\)", r"\(U_E = \frac{U_B}{2}\)", r"\(U_E = U_B\)", r"\(U_E \gt U_B\)"),
  ["C"],
  p(r"Energy density in electric field \(U_E = \frac{1}{2}\varepsilon_0E^2\)",
    r"Energy density in magnetic field \(U_B = \frac{1}{2}\frac{B^2}{\mu_0}\)",
    r"\(\frac{U_E}{U_B} = \frac{\mu_0\varepsilon_0E^2}{B^2} = \frac{C^2}{C^2} = 1\)",
    r"\(C = \frac{1}{\sqrt{\mu_0\varepsilon_0}}\) and \(\frac{E}{B} = C\)"))

at(14)

q(29, "Electric Charges and Fields",
  p(r"Two point charges \(q_1(\sqrt{10}\ \mu\text{C})\) and \(q_2(-25\ \mu\text{C})\) are placed on the x-axis at x = 1 m and x = 4 m respectively. The electric field (in V/m) at a point y = 3 m on y-axis is, [take \(\frac{1}{4\pi\in_0} = 9 \times 10^9\ \text{Nm}^2\text{C}^{-2}\)]"),
  opts(r"\((-81\hat{i} + 81\hat{j}) \times 10^2\)", r"\((81\hat{i} - 81\hat{j}) \times 10^2\)",
       r"\((63\hat{i} - 27\hat{j}) \times 10^2\)", r"\((-63\hat{i} + 27\hat{j}) \times 10^2\)"),
  ["C"],
  p(img(29, 14, (185, 680, 505, 870), "the point (0, 3) on the y-axis with the charge root-10 microcoulomb at x = 1 and the charge minus 25 microcoulomb at x = 4 on the x-axis; the fields E1 (away from the first charge) and E2 (towards the second charge) are drawn at the point"),
    r"Electric field due to \(\sqrt{10}\ \mu\)C charge",
    img(29, 14, (185, 925, 420, 1114), "right triangle with the root-10 microcoulomb charge at the foot, horizontal side 1, vertical side 3, hypotenuse root 10, and E1 making angle theta with the vertical at the top"),
    r"\(|E_1| = \frac{k \times \sqrt{10} \times 10^{-6}}{10} = \frac{9 \times 10^3}{\sqrt{10}}\)",
    r"\(\vec{E}_1 = E_1\sin\theta\,i + E_1\cos\theta\,j\)",
    r"\(\vec{E}_1 = \frac{9 \times 10^3}{\sqrt{10}}\left[\frac{-3}{\sqrt{10}}i + \frac{1}{\sqrt{10}}j\right] = 9 \times 10^2(-3i + j)\)",
    r"Electric field due to \(-25\mu\)C charge",
    img(29, 15, (200, 110, 430, 296), "right triangle from the point (0, 3) to the minus 25 microcoulomb charge with vertical side 3, hypotenuse 5 and E2 making angle theta with the vertical"),
    r"\(|E_2| = \frac{K \times 25 \times 10^{-6}}{25} = 9 \times 10^3\)",
    r"\(E_2 = E_2\sin\theta\,i - E_2\cos\theta\,j\)",
    r"\(\vec{E}_2 = 9 \times 10^3\left[\frac{4}{5}i - \frac{3}{5}j\right]\)",
    r"\(= 18 \times 10^2\,[4i - 3j]\)",
    r"\(\vec{E} = \vec{E}_1 + \vec{E}_2 = 10^2[63i - 27j]\)",
    "Option (3)"),
  note="The printed working for E1 swaps sin and cos (it gives 9 x 10^2 (-3i + j); the geometry gives 9 x 10^2 (-i + 3j)), and the working does not add up to the final line as printed. The printed answer, option (3), is correct and is kept.")

at(15)

q(30, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p(r"Ge and Si diodes start conducting at 0.3 V and 0.7 V respectively. In the following figure if Ge diode connection are reversed, the value of \(V_0\) changes by : (assume that the Ge diode has large breakdown voltage)",
    img(30, 15, (410, 615, 810, 820), "a 12 V battery in series with a parallel pair of a Ge diode and a Si diode (in the same direction) and a 5 kilo-ohm resistor to ground; the output V0 is taken across the resistor")),
  opts("0.4 V", "0.6 V", "0.8 V", "0.2 V"),
  ["A"],
  p(img(30, 15, (180, 865, 500, 1010), "equivalent circuit with a 12 V battery, a 0.3 V cell (the conducting Ge diode) and a 5 kilo-ohm resistor in series, output V0 across the resistor"),
    r"Initial output \(V_0 = 12 - 0.3 = 11.7\) Volt",
    "When Ge is reversed only Si diode will work",
    img(30, 15, (180, 1085, 500, 1235), "equivalent circuit with a 12 V battery, a 0.7 V cell (the conducting Si diode) and a 5 kilo-ohm resistor in series, output V0 across the resistor"),
    r"Output voltage \(= 12 - 0.7 = 11.3\) V",
    r"Change in output voltage \(= 11.7 - 11.3 = 0.4\) volt"))

paper.save()
