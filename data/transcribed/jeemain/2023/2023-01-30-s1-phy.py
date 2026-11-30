"""30 Jan 2023 Shift 1, Physics (Q1-Q30), from Resonance's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2023-01-30-s1-phy")
q, img, at = paper.q, paper.img, paper.at

at(2)

q(1, "Atoms",
  p(r"Speed of an electron Bohr's 7<sup>th</sup> orbit for Hydrogen atom is \(3.6 \times 10^6\) m/s. The corresponding speed of the electron in 3<sup>rd</sup> orbit, in m/s is :"),
  opts(r"\(3.6 \times 10^6\)", r"\(7.5 \times 10^6\)", r"\(1.8 \times 10^6\)", r"\(8.4 \times 10^6\)"),
  ["D"],
  p(r"\(V = V_0 \frac{z}{n}\) m/s",
    r"\(3.6 \times 10^6 = V_0 \frac{1}{7}\ \ \ldots(1)\) [z = 1 for H-atom]",
    r"\(V_{3rd} = V_0 \frac{1}{3}\ \ \ldots(2)\)",
    r"(2)/(1)",
    r"\(V_{3rd} = V_0 \frac{1}{3}\)",
    r"\(3.6 \times 10^6 = \frac{7}{3} \times 3.6 \times 10^6 = 8.4 \times 10^6\) m/s"))

q(2, "Electromagnetic Waves",
  p("A sinusoidal carrier voltage is amplitude modulated. The resultant amplitude modulated wave has maximum and minimum amplitude of 120 V and 80 V respectively. The amplitude of each sideband is:"),
  opts("10 V", "5 V", "20 V", "15 V"),
  ["A"],
  p(r"Given \(A_C + A_m = 120\ \ \ldots(1)\)",
    r"\(A_C - A_m = 80\ \ \ldots(2)\)",
    r"Form equation (1) + (2)",
    r"\(2A_C = 200 \Rightarrow A_C = 100\) mV",
    r"So \(A_m = 20\) mV",
    r"Side band amplitude = \(\frac{\mu A_C}{2} = \frac{\frac{A_m}{A_C} \times A_C}{2} = \frac{20}{2} = 10\) mV"))

q(3, "Current Electricity",
  p(r"The charge flowing in a conductor changes with time as \(Q(t) = \alpha t - \beta t^2 + \gamma t^3\). Where \(\alpha\), \(\beta\) and \(\gamma\) are constants. Minimum value of current is:"),
  opts(r"\(\alpha - \frac{\gamma^2}{3\beta}\)", r"\(\beta - \frac{\alpha^2}{3\gamma}\)",
       r"\(\alpha - \frac{\beta^2}{3\gamma}\)", r"\(\alpha - \frac{3\beta^2}{\gamma}\)"),
  ["C"],
  p(r"\(i = \frac{dq}{dt} = \alpha - 2\beta t + 3\gamma t^2\)",
    r"\(di/dt = -2\beta + 6\gamma t\)",
    r"\(di/dt = 0\)",
    r"\(-2\beta + 6\gamma t = 0\)",
    r"\(t = \beta/3\gamma\)",
    r"\(d^2i/dt^2 = 6\gamma\) which is positive (a minimum)",
    r"\(i_{min} = \alpha - 2\beta\left(\frac{\beta}{3\gamma}\right) + 3\gamma\left(\frac{\beta}{3\gamma}\right)^2 = \alpha - \frac{2\beta^2}{3\gamma} + \frac{\beta^2}{3\gamma} \Rightarrow i_{min} = \alpha - \frac{\beta^2}{3\gamma}\)"))

at(3)

q(4, "Mechanical Properties of Solids",
  p(r"Choose the correct relationship between Poisson ratio (\(\sigma\)), Bulk modulus (K) and modulus of rigidity (\(\eta\)) of given solid object:"),
  opts(r"\(\sigma = \frac{3K + 2\eta}{6K + 2\eta}\)", r"\(\sigma = \frac{6K - 2\eta}{3K - 2\eta}\)",
       r"\(\sigma = \frac{3K - 2\eta}{6K + 2\eta}\)", r"\(\sigma = \frac{6K - 2\eta}{3K - 2\eta}\)"),
  ["C"],
  p("As we know",
    r"\(Y = 2\eta\,(1 + \sigma)\ \ \ldots\)(i)",
    r"\(Y = 3K\,(1 - 2\sigma)\ \ \ldots\)(ii)",
    "From equation (i) and (ii)",
    r"\(2\eta\,(1 + \sigma) = 3K\,(1 - 2\sigma)\); \(2\eta + 2\eta\sigma = 3K - 6K\sigma\); \(2\eta\sigma + 6K\sigma = 3K - 2\eta\)",
    r"\(\sigma = \frac{3K - 2\eta}{6K + 2\eta}\)"))

q(5, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p("The output waveform of the given logical circuit for the following inputs A and B as shown below is:",
    img(5, 3, (440, 470, 780, 845), "two-stage logic circuit: A and B each feed both inputs of a NAND gate, and the outputs of these two gates feed a third NAND gate with output Y; below it the input waveforms A and B against times t1 to t6")),
  opts(img(5, 3, (165, 850, 460, 940), "output waveform (1): high until t2, low from t2 to t3, high from t3 onwards"),
       img(5, 3, (600, 850, 900, 940), "output waveform (2): high until t2, then low except for a high pulse between t4 and t5"),
       img(5, 3, (165, 960, 470, 1050), "output waveform (3): low until t1, high from t1 to t4, low from t4 to t5, high from t5 onwards"),
       img(5, 3, (600, 960, 880, 1050), "output waveform (4): low until t2, high from t2 to t3, low from t3 onwards")),
  ["C"],
  p(img(5, 3, (165, 1095, 640, 1230), "A and B each pass through a NAND gate with both inputs joined, giving A-bar and B-bar, which feed the final NAND gate with output y"),
    r"\(\overline{A \cdot A} = \overline{A}\)",
    r"\(y = \overline{\overline{A} \cdot \overline{B}}\)",
    r"\(y = A + B\)",
    img(5, 3, (170, 1345, 445, 1405), "resulting output waveform: low, high, low, high")))

at(4)

q(6, "Electromagnetic Waves",
  p(r"A small object at rest, absorbs a light pules of power 20 mW and duration 300 ns. Assuming speed of light is \(3 \times 10^8\) m/s, the momentum of the object become equal to:"),
  opts(r"\(2 \times 10^{-17}\) kg m/s", r"\(1 \times 10^{-17}\) kg m/s", r"\(3 \times 10^{-17}\) kg m/s", r"\(0.5 \times 10^{-17}\) kg m/s"),
  ["A"],
  p(r"We know momentum \(p = E/C\)",
    "E = Energy",
    "C = speed of light",
    r"\(p = \frac{P \times t}{C}\)",
    r"\(p = \frac{20 \times 10^{-3} \times 300 \times 10^{-9}}{3 \times 10^8}\)",
    r"\(p = 2 \times 10^{-17}\) N.S"))

q(7, "Electrostatic Potential and Capacitance",
  p(r"Two isolated metallic solid spheres of radii R and 2R are charged such that both have same charge density \(\sigma\). The spheres are then connected by a thin conducting wire. If the new charge density of the bigger sphere is \(\sigma'\). The ratio \(\frac{\sigma'}{\sigma}\) is"),
  opts(r"\(5/3\)", r"\(9/4\)", r"\(5/6\)", r"\(4/3\)"),
  ["C"],
  p(r"\(Q_1 = \sigma \times 4\pi R^2 = \sigma A\)",
    r"\(Q_2 = \sigma \times 4\pi(2R)^2 = 4\sigma A\)",
    img(7, 4, (160, 690, 830, 860), "sphere of radius R with charge density sigma and area A, sphere of radius 2R with density sigma and area 4A, then the two spheres joined by a metallic wire carrying charges Q1' and Q2'"),
    r"\(Q_2' = \left(\frac{R_2}{R_1 + R_2}\right)(Q_{total}) = \left(\frac{2R}{R + 2R}\right)(\sigma A + 4\sigma A) = \frac{2}{3} \times 5\sigma A\)",
    r"\(Q_2' = \frac{10}{3}\sigma A\); \(\sigma' = \frac{Q_2'}{4A} = \frac{10}{4 \times 3}\sigma = \frac{5}{6}\sigma \Rightarrow \frac{\sigma'}{\sigma} = \frac{5}{6}\)"))

q(8, "Alternating Current",
  p(r"In a series LR circuit with \(X_L = R\), power factor is \(P_1\). If a capacitor of capacitance C with \(X_C = X_L\) is added to the circuit the power factor becomes \(P_2\). The ratio of \(P_1\) to \(P_2\) will be:"),
  opts("1 : 2", "1 : 3", "1 : 1", r"\(1 : \sqrt{2}\)"),
  ["D"],
  p(img(8, 4, (175, 1160, 445, 1340), "series circuit of inductor L, resistor R and AC source E"),
    r"If \(X_L = R\) (given)",
    "Then power factor",
    r"\(P_1 = \cos\theta_1 = \frac{R}{Z}\)",
    r"\(Z = \sqrt{R^2 + (X_L - X_C)^2} \Rightarrow Z = \sqrt{R^2 + R^2} = \sqrt{2}\,R \Rightarrow P_1 = \frac{R}{\sqrt{2}R} = \frac{1}{\sqrt{2}}\)",
    "Now a capacitor is added in the same circuit",
    img(8, 5, (175, 270, 445, 440), "series circuit of inductor L, capacitor C, resistor R and AC source E"),
    r"\(X_L = X_C\) (given)",
    r"This the resentence condition \(Z = R\)",
    r"\(P_2 = \cos\theta_2 = \frac{R}{R} = 1\), \(\frac{P_1}{P_2} = \frac{1}{\sqrt{2}}\)"))

at(5)

q(9, "Motion in a Straight Line",
  p("Match Column-I with Column-II:",
    img(9, 5, (160, 640, 760, 1280), "Column-I x-t graphs: (A) x rising with increasing slope, (B) x falling from x0 with decreasing slope, (C) x rising linearly then falling linearly (triangle), (D) x rising linearly. Column-II v-t graphs: (I) constant positive v, (II) v rising linearly from zero, (III) constant v then a drop to constant -v, (IV) v rising from -v0 towards zero"),
    "Choose the correct answer from the options given below:"),
  opts("A-I, B-III, C-IV, D-II", "A-II, B-IV, C-III, D-I", "A-II, B-III, C-IV, D-I", "A-I, B-II, C-III, D-IV"),
  ["B"],
  None)

at(6)

q(10, "Laws of Motion",
  p("The figure represents the momentum time (p-t) curve for a particle moving along an axis under the influence of the force. Identify the regions on the graph where the magnitude of the force is maximum and minimum respectively? If (t<sub>3</sub> – t<sub>2</sub>)t<sub>1</sub>"),
  opts("c and b", "a and b", "b and c", "c and a"),
  ["A"],
  p("From Newton's 2<sup>nd</sup> law",
    r"\(F = \frac{dP}{dt}\)",
    "i.e. slope of P &amp; t graph gives force",
    r"for \(F_{max}\) = slope is maximum",
    r"\(F_{min}\) = slop is minimum"),
  status='NEEDS_REVIEW',
  note="Still open: the p-t graph with regions a, b and c is not printed in the source, and the condition after 'If' is garbled (probably (t3 - t2) < t1). Get the figure from NTA's official paper and check the printed key, option 1 (c and b): force is the slope of the p-t graph, so the maximum is the steepest region and the minimum the flattest.")

q(11, "Ray Optics and Optical Instruments",
  p("A person has been using spectacles of power-1.0 Dioptre for distant vision and a separate reading glass of power 2.0 Dioptres. What is the least distance of distinct vision for this person:"),
  opts("10 cm", "40 cm", "30 cm", "50 cm"),
  ["D"],
  p("Let x be the near point distance",
    r"\(\frac{1}{-x} - \frac{1}{-25} = \frac{1}{50}\)",
    r"\(\frac{1}{25} - \frac{1}{50} = \frac{1}{x}\)",
    r"\(x = 50\) cm"))

q(12, "Mechanical Properties of Fluids",
  p("The height of liquid column raised in a capillary tube of certain radius when dipped in liquid A vertically is 5 cm. If the tube is dipped in a similar manner in another liquid B of surface tension and density double the values of liquid A, the height of liquid column raised in liquid B would be _____m."),
  opts("0.20", "0.5", "0.10", "0.05"),
  ["D"],
  p(r"We know \(h = \frac{2T\cos\theta}{\rho g R}\)",
    r"\(h_A = \frac{2T\cos\theta}{\rho g R}\ \ \ldots(1)\)",
    r"\(h_B = \frac{2(2T)\cos\theta}{2\rho g R}\ \ \ldots(2)\)",
    "From equation (1) and (2)",
    r"\(h_B = 5\) cm",
    r"\(h_B = 0.05\) m"))

q(13, "Thermodynamics",
  p("Heat is given to an ideal gas in an isothermal process.",
    "A. Internal energy of the gas will decrease.",
    "B. Internal energy of the gas will increase.",
    "C. Internal energy of the gas will not change.",
    "D. The gas will do positive work.",
    "E. The gas will do negative work.",
    "Choose the correct answer from the options given below:"),
  opts("C and D only", "B and D only", "A and E only", "C and E only"),
  ["A"],
  p("In isothermal process",
    r"\(\Delta T = 0\)",
    r"\(\Delta U = \frac{f}{2} nR\Delta T\)",
    r"\(\Delta U = 0\)",
    r"\(\Delta Q = W\)"))

at(7)

q(14, "Moving Charges and Magnetism",
  p(r"The magnetic moments associated with two closely wound circular coils A and B of radius \(r_A = 10\) cm and \(r_B = 20\) cm respectively are equal if: (Where \(N_A, I_A\) and \(N_B, I_B\) are number of turn and current of A and B respectively)"),
  opts(r"\(2N_AI_A = N_BI_B\)", r"\(N_A = 2N_B\)", r"\(N_AI_A = 4N_BI_B\)", r"\(4N_AI_A = N_BI_B\)"),
  ["C"],
  p(r"\(\vec{M} = Ni\vec{A}\)",
    r"\(M_A = M_B\)",
    r"\(N_AI_A\pi(1)^2 = N_BI_B\,\pi(2)^2\)",
    r"\(N_AI_A = 4N_BI_B\)"))

q(15, "Moving Charges and Magnetism",
  p(r"A massless square loop, of wire of resistance \(10\,\Omega\), supporting a mass of 1g, hangs vertically with one of its sides in a uniform magnetic field of \(10^3\) G, directed outwards in the shaded region. A dc voltage V is applied to the loop. For what value of V, the magnetic force will exactly balance the weight of the supporting mass of 1g? (If sides of the loop = 10 cm, g = 10 ms<sup>–2</sup>)",
    img(15, 7, (500, 470, 690, 705), "square loop with its top side in the shaded magnetic field region, a battery V in its right side and a mass m hanging from its bottom")),
  opts(r"\(\frac{1}{10}\) V", "1 V", "100 V", "10 V"),
  ["D"],
  p(r"Given \(B = 10^3\) Gauss \(= 10^3 \times 10^{-4}\) T",
    r"\(B = 0.1\) T, \(R = 10\,\Omega\), \(\ell = 10\) cm, \(m = 1\) gm.",
    r"\(\therefore F = i\ell B\)",
    r"\(mg = i\ell B\)",
    r"\(1 \times 10^{-3} \times 10 = \frac{V}{R} \times 10 \times 10^{-2} \times 10^{-1}\)",
    r"\(V = 10\) Volt"))

q(16, "System of Particles and Rotational Motion",
  p("A ball of mass 200 g rests on a vertical post of height 20 m. A bullet of mass 10 g, travelling in horizontal direction, hits the centre of the ball. After collision both travels independently. The ball hits the ground at a distance 30 m and the bullet at a distance of 120 m from the foot of the post. The value of initial velocity of the bullet will be (if g = 10 m/s<sup>2</sup>):"),
  opts("400 m/s", "360 m/s", "60 m/s", "120 m/s"),
  ["B"],
  p(img(16, 7, (180, 1170, 440, 1380), "ball of mass 200 g with the 10 g bullet on top of a 20 m post; the ball lands 30 m and the bullet 120 m from the foot of the post"),
    r"Time of Flight: \(\frac{1}{2}gT^2 = H\)",
    r"\(20 = \frac{1}{2} \times 10 \times T^2\)",
    r"\(t = 2\) sec.",
    r"speed after collision of ball \(30 = V \times 2 \Rightarrow V = 15\) m/ sec.",
    r"speed after collision of bullet \(120 = V' \times 2 \Rightarrow V' = 60\) m/sec.",
    "an It is elastic collision so initial if momentum final momenta",
    r"\(10 \times 10^{-3} \times u = 10 \times 10^{-3} \times 60 + 200 \times 10^{-3} \times 15\)",
    r"\(10u = 600 + 3000\)",
    r"\(u = \frac{3600}{10} = 360\)"))

at(8)

q(17, "Thermal Properties of Matter",
  p(r"The pressure (P) and temperature (T) relationship of an ideal gas obeys the equation \(PT^2\) = constant. The volume expansion coefficient of the gas will be:"),
  opts(r"\(3T^2\)", r"\(\frac{3}{T^2}\)", r"\(\frac{3}{T^3}\)", r"\(\frac{3}{T}\)"),
  ["D"],
  p(r"If \(PT^2 = C\)  \(\ldots(1)\)",
    "From ideal gas equation",
    r"\(PV = nRT\)",
    r"\(P = \frac{nRT}{V}\)",
    "Put value of P in equation (1)",
    r"\(\left(\frac{nRT}{V}\right)T^2 = C\)",
    r"\(\frac{T^3}{V} = C'\)  \(\ldots(2)\)",
    "Differentiating the equation with respect to T",
    r"\(-\frac{T^3}{V^2}\frac{dV}{dT} + \frac{1}{V}3T^2 = 0\); \(\frac{dV}{dT} = \frac{3T^2}{V} \times \frac{V^2}{T^3}\)",
    r"\(dV = \frac{3}{T}V\,dT\); \(dV = \gamma V\,dT\)",
    "Compare both equation",
    r"\(\gamma = \frac{3}{T}\)"))

q(18, "Work, Energy and Power",
  p(r"As per the given figure, a small ball P slides down the quadrant of a circle and hits the other ball Q of equal mass which is initially at rest. Neglecting the effect of friction and assume the collision to be elastic, the velocity of ball Q after collision will be:(g = 10 m/s<sup>2</sup>)",
    img(18, 8, (430, 1150, 760, 1350), "ball P at the top of a quadrant of radius 20 cm sliding down to ball Q at rest on the horizontal surface at the bottom, Q moving off with velocity v")),
  opts("4 m/s", "0", "0.25 m/s", "2 m/s"),
  ["D"],
  p("Energy conservation for object P b/w point 1 and 2,",
    r"\(mgh = \frac{1}{2}mv_{P_2}^2\)",
    r"\(v_{P_2} = \sqrt{2gh}\)",
    r"\(= \sqrt{2 \times 10 \times 0.2}\)",
    r"\(v_{P_2} = 2\) m/s",
    "momentum conservation of the collision",
    r"\(m_P v_{P_2} = m_Q v_{Q_2}\)",
    r"\(m \times 2 = m\,v_{Q_2}\)",
    r"\(v_{Q_2} = 2\) m/s"))

at(9)

q(19, "Electric Charges and Fields",
  p(r"Electric field in a certain region is given by \(\vec{E} = \left(\frac{A}{x^2}\hat{i} + \frac{B}{y^3}\hat{j}\right)\). The SI unit of A and B are:"),
  opts(r"\(\mathrm{Nm^2C^{-1}};\ \mathrm{Nm^3C^{-1}}\)", r"\(\mathrm{Nm^3C};\ \mathrm{Nm^2C}\)",
       r"\(\mathrm{Nm^2C};\ \mathrm{Nm^3C}\)", r"\(\mathrm{Nm^3C^{-1}};\ \mathrm{Nm^2C^{-1}}\)"),
  ["A"],
  p(r"\(E = \frac{A}{x^2}\)",
    r"\(\Rightarrow \mathrm{NC^{-1}} = \frac{A}{\mathrm{m^2}}\)",
    r"\([A] = \mathrm{Nm^2C^{-1}}\)",
    r"\(E = \frac{B}{y^3}\)",
    r"\(\mathrm{NC^{-1}} = \frac{B}{\mathrm{m^3}}\)",
    r"\([B] = \mathrm{Nm^3C^{-1}}\)"))

q(20, "Gravitation",
  p(r"If the gravitational field in the space is given as \(\left(-\frac{K}{r^2}\right)\) Taking the reference point to be at r = 2 cm with gravitational potential V = 10 J/kg. Find the gravitational potential at r = 3 cm in SI unit (Given, that K = 6 Jcm/kg)"),
  opts("11", "10", "12", "9"),
  ["A"],
  p(r"Given \(\rightarrow E = \frac{-K}{r^2}\)",
    r"\(\frac{-dV}{dr} = -\frac{K}{r^2}\)",
    r"\(\Rightarrow \int_{10}^{V} dV = \int_{2}^{3} \frac{K\,dr}{r^2}\)",
    r"\(\Rightarrow V - 10 = K\left[-\frac{1}{r}\right]_2^3\)",
    r"\(V - 10 = K\left(\frac{1}{2} - \frac{1}{3}\right)\)",
    r"\(V - 10 = K\frac{(3 - 2)}{6}\)",
    r"\(V - 10 = K \times \frac{1}{6}\)",
    r"\(V - 10 = 6 \times \frac{1}{6}\)",
    r"\(V = 10 + 1 = 11\)"))

q(21, "Experimental Skills",
  p(r"In an experiment for estimating the value of focal length of converging mirror, image of an object placed at 40 cm from the pole of the mirror is formed at distance 120 cm from the pole of the mirror. These distances are measured with a modified scale in which there are 20 small divisions in 1 cm. The value of error in measurement of focal length of the mirror is \(\frac{1}{K}\) cm. The value of K is"),
  [],
  {"value": 32, "tolerance": 0},
  p(r"\(\frac{1}{v} + \frac{1}{u} = \frac{1}{f}\)",
    r"\(-\frac{1}{120} + \frac{1}{-40} = \frac{1}{f}\)",
    r"\(f = -\frac{(120 \times 40)}{160} = -30\) cm",
    r"\(\frac{\Delta f}{f^2} = \frac{\Delta v}{v^2} + \frac{\Delta u}{u^2} \Rightarrow \Delta v = \Delta u = \frac{1}{20}\) cm \(\Rightarrow \frac{\Delta f}{30^2} = \Delta u\left(\frac{1}{40^2} + \frac{1}{120^2}\right)\)",
    r"\(\Delta f = 30^2 \times \frac{1}{20}\left(\frac{1}{40^2} + \frac{1}{120^2}\right) \Rightarrow \Delta f = \frac{1}{32}\)"))

q(22, "Experimental Skills",
  p(r"In a screw gauge, there are 100 divisions on the circular scale and the main scale moves by 0.5 mm on a complete rotation of the circular scale. The zero of circular scale lies 6 divisions below the line of graduation when two studs are brought in contact with each other. When a wire is placed between the studs, 4 linear scale divisions are clearly visible while 46<sup>th</sup> division the circular scale coincide with the reference line. The diameter of the wire is_______\(\times 10^{-2}\) mm."),
  [],
  {"value": 220, "tolerance": 0},
  p(r"L.C = \(\frac{\text{Pitch}}{\text{Number of divsion on circular scale}} = \frac{0.5\ \mathrm{mm}}{100} = 0.005\) mm",
    "Since pitch is 0.5 mm, so there must be 0.5 mm mark on the main scale",
    "The zero of circular scale lies 6 divisions below the line of graduation",
    "So, Zero error is positive then",
    r"Zero error = 6 CSD = \(6 \times 0.005\) mm = 0.03 mm",
    r"Measured thickness = MSR + (CSR) (L.C)",
    r"\(= (4 \times 0.5\ \mathrm{mm}) + (46)(0.005\ \mathrm{mm}) = 2.23\) mm",
    r"Actual thickness = Measured thickness – zero error = 2.23 mm – (0.03 mm) = 2.20 mm",
    r"\(= 220 \times 10^{-2}\) mm"),
  key='Verified on review (NTA key as quoted by Resonance: 22; Resonance: 220)',
  note="NTA's 22 cannot come from the data. LC = 0.5/100 = 0.005 mm, zero error +6 x 0.005 = +0.03 mm, reading 4 x 0.5 + 46 x 0.005 = 2.23 mm, diameter 2.20 mm = 220 x 10^-2 mm, as Resonance's working shows.")

at(10)

q(23, "System of Particles and Rotational Motion",
  p(r"A thin uniform rod of length 2m, cross sectional area 'A' and density 'd' is rotated about an axis passing through the centre and perpendicular to its length with angular velocity \(\omega\). If value of \(\omega\) in terms of its rotational kinetic energy E is \(\sqrt{\frac{\alpha E}{Ad}}\) then value of \(\alpha\) is_______."),
  [],
  {"value": 3, "tolerance": 0},
  p(r"\(I = \frac{ML^2}{12} = \frac{(d \times A \times 2) \times (2 \times 2)}{12} = \frac{2Ad}{3}\)",
    r"\(K.E = \frac{1}{2}I\omega^2 = \frac{1}{2} \times \frac{2Ad}{3} \times \omega^2 = E\)",
    r"\(\omega = \sqrt{\frac{3E}{Ad}}\)",
    r"So \(\alpha = 3\)"))

q(24, "Motion in a Straight Line",
  p(r"A horse rider covers half the distance with 5 m/s speed. The remaining part of the distance was travelled with speed 10 m/s for half the time and with speed 15 m/s for other half of the time. The mean speed of the rider averaged over the whole time of motion is \(\frac{x}{7}\) m/s. The value of x is______."),
  [],
  {"value": 50, "tolerance": 0},
  p(img(24, 11, (170, 670, 430, 775), "total distance d: first half d/2 at 5 m/s, then time t at 10 m/s and time t at 15 m/s"),
    r"avg. velocity = \(\frac{d}{\frac{d/2}{5} + 2t}\)",
    r"\(\Rightarrow \frac{d}{2} = 10t + 15t\)",
    r"\(d = 50t\)",
    r"\(\therefore 2t = \frac{d}{25}\)",
    r"avg velocity = \(\frac{d}{\frac{d/2}{5} + \frac{d}{25}} = \frac{d}{d\left[\frac{1}{10} + \frac{1}{25}\right]}\)",
    r"\(= \frac{250}{35} = \frac{50}{7}\)",
    r"\(\Rightarrow \frac{x}{7} = \frac{50}{7}\)",
    r"\(x = 50\)"))

at(12)

q(25, "Electromagnetic Induction",
  p(img(25, 12, (185, 120, 510, 330), "inductor L = 6 H and resistor R = 12 ohm in series carrying I = 2 A towards the inductor, connected between terminal A and, through a cell E = 12 V, terminal B"),
    r"As per the given figure, if \(\frac{dI}{dt} = -1\) A/s then the value of \(V_{AB}\) at this instant will be_______V."),
  [],
  {"value": 30, "tolerance": 0},
  p("According to Kirchhoff's voltage law",
    r"\(V_B + 12 + L\frac{dI}{dt} + iR = V_A\)",
    r"\(V_A - V_B = 12 - 6 \times 1 + 2 \times 12 = 30\) V"))

q(26, "Wave Optics",
  p(r"In Young's double slit experiment, two slits \(S_1\) and \(S_2\) are 'd' distance apart and the separation from slits to screen is D (as shown in figure). Now if two transparent slabs of equal thickness 0.1 mm but refractive index 1.51 and 1.55 are introduced in the path of beam (\(\lambda = 4000\,\mathrm{\AA}\)) from \(S_1\) and \(S_2\) respectively. The central bright fringe spot will shift by_______ number of fringes.",
    img(26, 12, (470, 880, 760, 1075), "slits S1 and S2 a distance d apart, screen at distance D, a 0.1 mm slab of index 1.51 in front of S1 and a slab of index 1.55 in front of S2")),
  [],
  {"value": 10, "tolerance": 0},
  p(r"\((1.55 - 1.51)10^{-4} = \frac{dy}{D}\)",
    r"\(y = \frac{D}{d}(0.04 \times 10^{-4})\)",
    r"\(n\beta = \frac{D}{d} \times 0.04 \times 10^{-4}\)",
    r"\(\frac{n\lambda D}{d} = \frac{D}{d} \times 0.04 \times 10^{-4}\)",
    r"\(n = \frac{0.04 \times 10^{-4}}{\lambda} = \frac{0.04 \times 10^{-4}}{4 \times 10^{-7}} = 10\)",
    r"\(n = 10\)"))

at(13)

q(27, "Oscillations",
  p(r"The general displacement of a simple harmonic oscillator is \(x = A\sin\omega t\). Let T be its time period. The slope of its potential energy (U) - time (t) curve will be maximum when \(t = T/\beta\). The value of \(\beta\) is_______."),
  [],
  {"value": 8, "tolerance": 0},
  p(r"\(x = A\sin\omega t\)",
    "So Here we can see particle is at mean position and going towards right",
    r"So the potential Energy will be maximum at \(x = A\) (Extreme position)",
    r"So time taken by particle to travel \(x = 0\) to \(x = A\) in \(\frac{T}{8}\), T = Time period.",
    r"\(\frac{T}{\beta} = \frac{T}{8}\)",
    r"Hence \(\beta = 8\)"))

q(28, "Electrostatic Potential and Capacitance",
  p(r"A capacitor of capacitance 900 uF is charged by a 100 V battery. The capacitor is disconnected from the battery and connected to another uncharged identical capacitor such that one plate of uncharged capacitor connected to positive plate and another plate of uncharged capacitor connected to negative plate of the charged capacitor. The loss of energy in this process is measured as \(x \times 10^{-2}\) J. The value of x is_______."),
  [],
  {"value": 225, "tolerance": 0},
  p("As we know",
    r"capacitors of 900 \(\mu\)F at 0 V and 900 \(\mu\)F at 100 V joined together",
    r"\(\Delta H = \frac{1}{2}\frac{C_1C_2}{C_1 + C_2}(V_1 - V_2)^2\)",
    r"\(\Delta H = \frac{1}{2} \times \frac{900 \times 900 \times 10^{-6} \times 10^{-6}}{(900 + 900) \times 10^{-6}}(100 - 0)^2\)",
    r"\(\Delta H = \frac{1}{2} \times \frac{900 \times 10^{-6}}{2}(100 - 0)^2\)",
    r"\(\Delta H = 225 \times 10^{-2}\) J"))

q(29, "Electromagnetic Waves",
  p(r"A point source of light is placed at the centre of curvature of a hemispherical surface. The source emits a power of 24 W. The radius of curvature of hemisphere is 10 cm and the inner surface is completely reflecting. The force on the hemisphere due to the light falling on it is __________\(\times 10^{-8}\) N."),
  [],
  {"value": 4, "tolerance": 0},
  p("For perfectly reflecting surface",
    r"\(F = \frac{2P'}{C}\)",
    "P' = Power received by surface",
    r"\(P' = \frac{P}{4\pi R^2} \times \pi R^2 = \frac{24}{4} = 6\) W, \(F = \frac{2 \times 6}{3 \times 10^8} = 4 \times 10^{-8}\) N"))

at(14)

q(30, "Current Electricity",
  p(r"In the following circuit, the magnitude of current \(I_1\), is_______A.",
    img(30, 14, (460, 145, 740, 420), "circuit with 2 ohm, 1 ohm, 1 ohm and 2 ohm resistors, a 5 V cell with a 1 ohm resistor (current I2) and a 2 V cell carrying current I1, with I3 in the top 2 ohm resistor")),
  [],
  {"value": 1.5, "tolerance": 0},
  p(img(30, 14, (170, 465, 460, 760), "the same circuit with node potentials: y volts on the left side, x volts at the junction B, 2 V at the top right and 0 V at the bottom"),
    "Junction law at A",
    r"\(\frac{y}{2} + \frac{y - 2}{2} + \frac{y - x - 5}{1} = 0\)",
    r"\(2y - x = 6\)  \(\ldots(1)\)",
    "Junction law at B",
    r"\(\frac{x + 5 - y}{1} + \frac{x}{1} + \frac{x - 2}{1} = 0\)",
    r"\(3x - y = -3\)  \(\ldots(2)\)",
    "From (1) &amp; (2)",
    r"\(x = 0,\ y = 3\)",
    r"Now \(I_1 = -\frac{1}{2} + 2 = 1.5\) A"),
  key='Verified on review (NTA key as quoted by Resonance: 1; Resonance: 1.5)',
  note="NTA's 1 does not fit the circuit. Node analysis (bottom at 0 V) gives x = 0, y = 3 V and I1 = 2 - 0.5 = 1.5 A, and the magnitude stays 1.5 A whichever way the two cells are taken to point.")

paper.save()
