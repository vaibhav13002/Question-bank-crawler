"""2 Sep 2020 Shift 2, Physics (Q1-Q25 as printed), from Resonance's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2020-09-02-s2-phy")
q, img, at = paper.q, paper.img, paper.at

at(3)

q(1, "System of Particles and Rotational Motion",
  p(r"Two uniform circular discs are rotating independently in the same direction around their common axis passing through their centres. The moment of inertia and angular velocity of the first disc are 0.1 kg-m<sup>2</sup> and 10 rad s<sup>&minus;1</sup> respectively while those for the second one are 0.2 kg-m<sup>2</sup> and 5 rad s<sup>&minus;1</sup> respectively. At some instant they get stuck together and start rotating as a single system about their common axis with some angular speed. The kinetic energy of the combined system is :"),
  opts(r"\(\frac{20}{3}\) J", r"\(\frac{5}{3}\) J", r"\(\frac{10}{3}\) J", r"\(\frac{2}{3}\) J"),
  ["A"],
  p(img(1, 3, (205, 505, 655, 612), "two discs rotating separately about a common vertical axis with angular velocities omega 1 and omega 2 and moments of inertia I1 and I2, and then stuck together rotating with angular velocity omega"),
    "Common angular velocity from angular momentum conversation",
    r"\(\omega = \frac{I_1\omega_1 + I_2\omega_2}{I_1 + I_2} = \frac{0.1 \times 10 + 0.2 \times 5}{0.1 + 0.2} = \frac{20}{3}\)",
    "Final K.E.",
    r"\(K_f = \frac{1}{2}I_1\omega^2 + \frac{1}{2}I_2\omega^2\)",
    r"\(= \frac{1}{2}(0.1 + 0.2) \times \left(\frac{20}{3}\right)^2 \Rightarrow k_f = \frac{20}{3}\)"))

q(2, "Thermal Properties of Matter",
  p(r"When the temperature of metal wire is increased from 0&deg;C to 10&deg;C, its length increases by 0.02%. The percentage change in its mass density will be closed to :"),
  opts("0.8", "0.008", "2.3", "0.06"),
  ["D"],
  p(r"\(\Delta\ell = \ell\alpha\Delta t\)",
    r"\(\alpha = \frac{\Delta\ell}{\ell\Delta T} = \frac{0.02}{100 \times 10}\); \(\alpha = 2 \times 10^{-5}\)",
    r"\(\gamma = 3\alpha = 6 \times 10^{-5}\)",
    r"\(\frac{\Delta V}{V} = \gamma \times \Delta T\); \(\frac{\Delta V}{V} \times 100 = (6 \times 10^{-5} \times 10 \times 100) = 6 \times 10^{-2}\)",
    "Volume increase by 0.06% therefore density decrease by 0.06%."))

q(3, "Mechanical Properties of Fluids",
  p(r"A capillary tube made of glass of radius 0.15 mm is dipped vertically in a beaker filled with methylene iodide (surface tension = 0.05 Nm<sup>&minus;1</sup>, density = 667 kg m<sup>&minus;3</sup>) which rises to height h in the tube. It is observed that the two tangents drawn from liquid-glass interfaces (from opp. sides of the capillary) make an angle of 60&deg; with one another. Then h is close to (g = 10 ms<sup>&minus;2</sup>)"),
  opts("0.087 m", "0.137 m", "0.172 m", "0.049 m"),
  ["A"],
  p(r"\(h = \frac{2T\cos\theta}{\rho g r}\)  \(\theta = 30^\circ\)  \(\rho = 667\) kg/m<sup>3</sup>; \(T = 1/20\) Nm<sup>&minus;1</sup>; \(r = 0.15 \times 10^{-3}\)",
    img(3, 4, (235, 180, 385, 358), "a capillary tube with a concave meniscus, the two tangents at the walls making 60 degrees with each other, each at 30 degrees to the wall"),
    r"\(= \frac{2 \times \frac{1}{20} \times \frac{\sqrt{3}}{2}}{667 \times 10 \times 0.15 \times 10^{-3}} = 0.087\) m"))

at(4)

q(4, "Moving Charges and Magnetism",
  p(r"The figure shows a region of length '\(\ell\)' with a uniform magnetic field of 0.3 T in it and a proton entering the region with velocity \(4 \times 10^5\) ms<sup>&minus;1</sup> making an angle 60&deg; with the field. If the proton completes 10 revolution by the time it cross the region shown, '\(\ell\)' is close to (mass of proton = \(1.67 \times 10^{-27}\) kg, charge of the proton = \(1.6 \times 10^{-19}\) C)",
    img(4, 4, (495, 556, 730, 742), "a region of length l between two vertical lines with a uniform magnetic field B pointing to the right; a proton enters from the left at 60 degrees to the field")),
  opts("0.22 m", "0.88 m", "0.44 m", "0.11 m"),
  ["C"],
  p(r"\(\ell = 10 \times\) pitch",
    r"\(= 10 \times v\cos 60^\circ \times \frac{2\pi m}{qB}\)",
    r"\(\ell = \frac{10\pi mv}{qB}\)",
    r"Put in the value of given data we find \(\ell = 0.44\)"))

q(5, "Thermodynamics",
  p(r"A heat engine is involved with exchange of heat of 1915 J, &minus;40J, +125 J and &minus;QJ, during one cycle achieving and efficiency of 50.0%. The value of Q is :"),
  opts("400 J", "980 J", "640 J", "40 J"),
  ["B"],
  p(r"I<sup>st</sup> case when \(Q_4\) is negative",
    r"\(\eta = \frac{W}{\Sigma Q_+} = \frac{Q_1 + Q_2 + Q_3 + Q_4}{Q_1 + Q_3} = 0.5\)",
    r"\(\Rightarrow \frac{1915 - 40 + 125 + Q_4}{1915 + 125} = 0.5\)",
    r"\(\Rightarrow 1915 - 40 + 125 + Q_4 = 1020\)",
    r"\(\Rightarrow Q_4 = 1020 - 2000 \Rightarrow Q_4 = -Q = -980\) J",
    r"Q = 980 J",
    r"II<sup>nd</sup> case when \(Q_4\) is Positive",
    r"\(\frac{W}{\Sigma Q_+} = \frac{Q_1 + Q_2 + Q_3 + Q_4}{Q_1 + Q_3 + Q_4} = 0.5\)",
    r"\(Q_4 = -1960\)"))

at(5)

q(6, "Atoms",
  p(r"In a hydrogen atom the electron makes a transition from \((n + 1)^{th}\) level to the n<sup>th</sup> level. If n &gt;&gt; 1, the frequency of radiation emitted is proportional to :"),
  opts(r"\(\frac{1}{n^4}\)", r"\(\frac{1}{n}\)", r"\(\frac{1}{n^3}\)", r"\(\frac{1}{n^2}\)"),
  ["C"],
  p(r"\(E_n = -\frac{Rhc}{n^2}\)",
    r"\(E_{n+1} = -\frac{Rhc}{(n+1)^2}\)",
    r"\(\Delta E = E_{n+1} - E_n\)",
    r"\(h\nu = Rhc\left[\frac{1}{n^2} - \frac{1}{(n+1)^2}\right]\)",
    r"\(\nu = R.c\left[\frac{(n+1)^2 - n^2}{n^2(n+1)^2}\right]\)",
    r"\(\nu = R.c\left[\frac{1 + 2n}{n^2(n+1)^2}\right]\)",
    r"\(n \gg 1 \Rightarrow \nu = R.c\left[\frac{2n}{n^2 \times n^2}\right] = \frac{2RC}{n^3}\)",
    r"\(\nu \propto \frac{1}{n^3}\)"))

q(7, "Wave Optics",
  p(r"In a Young's double slit experiment, 16 fringes are observed in a certain segment of the screen when light of wavelength 700 nm is used. If the wavelength of light is changed to 400 nm, the number of fringes observed in the same segment of the screen would be :"),
  opts("24", "18", "28", "30"),
  ["C"],
  p(r"\(y = \frac{m_1 D\lambda_1}{d} = \frac{mD\lambda_2}{d}\)",
    r"\(\frac{m_2}{m_1} = \frac{\lambda_1}{\lambda_2} \Rightarrow m_2 = \frac{700}{400} \times 16 = 28\)"))

q(8, "Current Electricity",
  p(r"A potentiometer wire PQ of 1m length is connected to a standard cell \(E_1\). Another cell \(E_2\) of emf 1.02 V is connected with a resistance 'r' and switch S (as shown in figure). With switch S open, the null position is obtained at a distance of 49 cm from Q. The potential gradient in the potentiometer wire is :",
    img(8, 5, (455, 1030, 770, 1230), "potentiometer wire PQ connected across a standard cell E1; cell E2 in series with a galvanometer G and a jockey J, with a resistance r and switch S connected across E2")),
  opts("0.01 V/cm", "0.04 V/cm", "0.03 V/cm", "0.02 V/cm"),
  ["D"],
  p(r"\(X = V/\ell\)",
    r"\(x = \frac{1.02}{49}\)",
    r"\(= 0.02\) volt/cm"))

at(6)

q(9, "Oscillations",
  p("The displacement time graph of a particle executing SHM is given in figure : (sketch is schematic and not to scale)",
    img(9, 6, (410, 285, 812, 447), level=225, alt="displacement against time for SHM: starts at zero displacement, crosses the time axis at T/4, reaches a minimum at 2T/4, crosses again at 3T/4, and crosses at 5T/4 with a maximum between 3T/4 and 5T/4; T is marked on the axis"),
    "Which of the following statements is/are true for this motion ?",
    r"(A) The force is zero at \(t = \frac{3T}{4}\)",
    r"(B) The acceleration is maximum at t = T",
    r"(C) The speed is maximum at \(t = \frac{T}{4}\)",
    r"(D) The P.E. is equal to K.E. of the oscillation at \(t = \frac{T}{2}\)"),
  opts("(B), (C) and (D)", "(A) and (D)", "(A), (B) and (D)", "(A), (B) and (C)"),
  ["D"],
  p("From graph equation of SHM.",
    r"\(X = A\cos\omega t\)",
    r"(A) at \(\frac{3T}{4}\) particle at mean position",
    r"\(\therefore a = 0\)",
    r"F = 0",
    "(B) at T particle again at extreme position so acceleration is maximum",
    r"(C) at \(t = \frac{T}{4}\), particle is at mean position so velocity maximum.",
    r"\(\therefore a = 0\)",
    "(D) KE = PE",
    r"\(\frac{1}{2}k(A^2 - x^2) = \frac{1}{2}kx^2\)",
    r"\(A^2 = 2x^2\)",
    r"\(x = \frac{+A}{\sqrt{2}}\)",
    r"\(\frac{A}{\sqrt{2}} = A\cos\omega t\)",
    r"\(t = T/8\)",
    r"\(\therefore\) A, B and C are correct"))

at(7)

q(10, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p(r"In the following, digital circuit, what will be the output a 'Z', when the input (A,B) are (1,0), (0,0), (1,1), (0,1)",
    img(10, 7, (400, 148, 820, 292), level=225, alt="a logic circuit with inputs A and B: a NAND gate and an OR gate take A and B; their outputs feed an AND gate, and the NAND output and the AND output feed a final NOR gate whose output is Z")),
  opts("1,1,0,1", "0,1,0,0", "1,0,1,1", "0,0,1,0"),
  ["D"],
  p(img(10, 7, (250, 355, 910, 575), "the same circuit redrawn with gate inputs labelled A and B: a NAND of A and B, an OR of A and B, an AND giving P, and a final NOR giving X"),
    r"Truth table (columns A, B, \(\overline{A.B}\), \(\overline{A+B}\), \(P = (\overline{AB}).(\overline{A+B})\), \(Q = P + (\overline{AB})\), \(\overline{Q} = X\)):",
    r"A = 1, B = 0: 1, 0, 0, 1, X = 0",
    r"A = 0, B = 1: 1, 0, 0, 1, X = 0",
    r"A = 1, B = 1: 0, 0, 0, 0, X = 1",
    r"A = 0, B = 0: 1, 1, 1, 0, X = 0",
    r"\(\therefore\) option (i) is the Answer"),
  note="The source's last line says 'option (i) is the Answer', but its answer key and its truth table (X = 0, 0, 1, 0 for the inputs in the order asked) both give option (4).")

q(11, "Units and Measurement",
  p(r"In momentum (P), area (A) and time (T) are taken to be the fundamental quantities then the dimensional formula for energy is :"),
  opts(r"\([P^2 AT^{-2}]\)", r"\([P^{-1} AT^{-1}]\)", r"\([PA^{1/2}T^{-1}]\)", r"\([PA^{-1}T^{-2}]\)"),
  ["C"],
  p(r"Let dimension formula of energy will be",
    r"\(E = A^a\, T^b\, P^c\)",
    r"\(P = M^1L^1T^{-1}\)",
    r"\(A = L^2\)",
    r"\(T = T^1\)",
    r"\(M^1L^2T^{-2} = M^c L^{2a+c} T^{b-c}\)",
    "by comparison",
    r"\(C = 1\) .....(1)",
    r"\(2a + c = 2\) .....(2)",
    r"\(b - c = -2\) .....(3)",
    r"\(c = 1,\ a = 1/2,\ b = -1\)",
    r"\(E = A^{1/2}\, T^{-1} P^1\)"))

at(8)

q(12, "Electrostatic Potential and Capacitance",
  p(r"A charge Q is distributed over two concentric conducting thin spherical shells radii r and R (R &gt; r). If the surface charge densities on the two shells are equal, the electric potential at the common centre is :",
    img(12, 8, (545, 160, 672, 282), level=225, alt="two concentric circles with radii r (inner) and R (outer) marked from the common centre")),
  opts(r"\(\frac{1}{4\pi\epsilon_0}\frac{(2R + r)}{(R^2 + r^2)}Q\)", r"\(\frac{1}{4\pi\epsilon_0}\frac{(R + r)}{2(R^2 + r^2)}Q\)", r"\(\frac{1}{4\pi\epsilon_0}\frac{(R + 2r)Q}{2(R^2 + r^2)}\)", r"\(\frac{1}{4\pi\epsilon_0}\frac{(R + r)}{(R^2 + r^2)}Q\)"),
  ["D"],
  p(img(12, 8, (225, 385, 420, 595), "two concentric spherical shells with centre C, the inner of radius r and the outer of radius R, both carrying surface charge density sigma"),
    r"\(Q_1 = \sigma 4\pi r^2\)",
    r"\(Q_2 = \sigma 4\pi R^2\)",
    r"\(\therefore Q = \sigma 4\pi(r^2 + R^2)\)",
    r"\(\therefore \sigma = \frac{Q}{4\pi(r^2 + R^2)}\)",
    r"\(V_C = \frac{KQ_1}{r} + \frac{KQ_2}{R}\)",
    r"\(= \frac{K\sigma 4\pi r^2}{r} + \frac{K\sigma 4\pi R^2}{R}\)",
    r"\(= K\sigma 4\pi(r + R)\)",
    r"\(= \frac{KQ4\pi(r + R)}{4\pi(r^2 + R^2)}\)",
    r"\(= \frac{KQ(r + R)}{(r^2 + R^2)}\)"))

q(13, "Electromagnetic Waves",
  p(r"In plane electromagnetic wave, the directions of electric field and magnetic field are represented by \(\hat{k}\) and \(2\hat{i} - 2\hat{j}\), respectively. What is the unit vector along direction of propagation of the wave."),
  opts(r"\(\frac{1}{\sqrt{2}}(\hat{j} + \hat{k})\)", r"\(\frac{1}{\sqrt{5}}(\hat{i} + 2\hat{j})\)", r"\(\frac{1}{\sqrt{5}}(2\hat{i} + \hat{j})\)", r"\(\frac{1}{\sqrt{2}}(\hat{i} + \hat{j})\)"),
  ["D"],
  p(r"\(\vec{E} \times \vec{B} \parallel \vec{C}\)",
    r"\(\hat{E} \times \hat{B} = \frac{1}{\sqrt{2}}\begin{vmatrix}\hat{i} & \hat{j} & \hat{k} \\ 0 & 0 & 1 \\ 1 & -1 & 0\end{vmatrix} = \frac{\hat{i} + \hat{j}}{\sqrt{2}} \Rightarrow \hat{C} = \frac{\hat{i} + \hat{j}}{\sqrt{2}}\)"))

at(9)

q(14, "Electric Charges and Fields",
  p(r"A small point mass carrying some positive charge on it, is released from the edge of a table. There is a uniform electric field in this region in the horizontal direction. Which of the following options then correctly describe the trajectory of the mass ? (Curves are drawn schematically and are not to scale)",
    img(14, 9, (535, 180, 695, 285), "the edge of a table (hatched, on the left) with the point mass at its corner, the electric field E pointing to the right, and axes x to the right and y downwards")),
  opts(img(14, 9, (241, 298, 385, 402), "graph of y against x: a curve rising steeply from the origin and flattening out (concave down)"),
       img(14, 9, (444, 298, 580, 402), "graph of y against x: a curve starting flat at the origin and rising ever more steeply (concave up)"),
       img(14, 9, (649, 285, 795, 395), "graph of y against x: a straight line rising from the origin"),
       img(14, 9, (850, 310, 975, 402), "graph of y against x: a curve falling from a high value on the y axis and flattening towards the x axis")),
  ["C"],
  p(img(14, 9, (258, 465, 785, 632), "the horizontal acceleration a_x = qE/m and vertical acceleration a_y = g combine into a net acceleration a pointing down and to the right; the net velocity starts along the horizontal and a_net points down and to the right"),
    "Net acceleration of particle is constant, initial velocity is zero therefore path is straight line."))

q(15, "Kinetic Theory",
  p("An ideal gas in a closed container is slowly heated. As its temperature increases, which of the following statements are true ?",
    "(A) the mean free path of the molecules decreases",
    "(B) the mean collision time between the molecules decreases.",
    "(C) the mean free path remains unchanged.",
    "(D) the mean collision time relations unchanged."),
  opts("(A) and (D)", "(A) and (B)", "(B) and (C)", "(C) and (D)"),
  ["C"],
  p("As we know mean free path",
    r"\(\lambda = \frac{1}{\sqrt{2}\left(\frac{N}{V}\right)\pi d^2}\)",
    "N = no. of molecule",
    "V = volume of container",
    "d = diameter of molecule",
    "Velocity constant and no. of molecules are same.",
    "So mean free path remains same.",
    "As temperature increases no. of collision increases so relaxation time decrease."))

at(10)

q(16, "Moving Charges and Magnetism",
  p(r"A carrying current I is bent in the shape ABCDEFA as shown, where rectangle ABCEA and ADEFA are perpendicular to each other. If the sides of the rectangles are of lengths a and b, then the magnitude and direction of magnetic moment of the loop ABCDEFA is :",
    img(16, 10, (505, 183, 725, 315), level=225, alt="a current-carrying loop in three dimensions with axes X, Y, Z: the rectangle A B C D lies in the XY plane with sides a (along X) and b (along Y), and the rectangle D E F A stands vertically along Z; the current I runs around the loop")),
  opts(r"\(\sqrt{2}abI\) along \(\left(\frac{\hat{j}}{\sqrt{2}} + \frac{\hat{k}}{\sqrt{2}}\right)\)", r"\(\sqrt{2}abI\) along \(\left(\frac{\hat{j}}{\sqrt{5}} + \frac{2\hat{k}}{\sqrt{5}}\right)\)", r"abI, along \(\left(\frac{\hat{j}}{\sqrt{5}} + \frac{2\hat{k}}{\sqrt{5}}\right)\)", r"abI, along \(\left(\frac{\hat{j}}{\sqrt{2}} + \frac{\hat{k}}{\sqrt{2}}\right)\)"),
  ["A"],
  p(img(16, 10, (215, 500, 405, 637), level=225, alt="the same loop with axes X, Y, Z, sides a and b, and current I"),
    "Loop ABCD",
    r"\(\vec{M}_1 = (abI)(\hat{k})\)",
    "For Loop DEFA",
    r"\(\vec{M}_2 = (abI)(\hat{j})\)",
    r"\(\vec{M} = \vec{M}_1 + \vec{M}_2\); \(\vec{M} = (abI)(\hat{j} + \hat{k})\)",
    r"\(\sqrt{2}abI\) along \(\left(\frac{\hat{j}}{\sqrt{2}} + \frac{\hat{k}}{\sqrt{2}}\right)\)"))

q(17, "Dual Nature of Radiation and Matter",
  p(r"A particle is moving 5 times as fast as an electron. The ratio of the de-Broglie wavelength of the particle to that of the electron is \(1.878 \times 10^{-4}\). The mass of the particle is close to :"),
  opts(r"\(1.2 \times 10^{-28}\) kg", r"\(9.7 \times 10^{-28}\) kg", r"\(9.1 \times 10^{-31}\) kg", r"\(4.8 \times 10^{-27}\) kg"),
  ["B"],
  p(r"\(\lambda = \frac{h}{mv}\)",
    r"\(\Rightarrow \frac{m'}{m} = \frac{v\lambda}{v'\lambda'} = \frac{1}{5} \times \frac{1}{1.878} \times 10^{-4} \times 9.1 \times 10^{-31}\)",
    r"\(m' = 9.7 \times 10^{-28}\) kg"),
  note="The working prints the factor as \\(10^{-4}\\); it should be \\(10^{4}\\) to give 9.7 x 10^-28 kg. The answer is unaffected.")

q(18, "Gravitation",
  p(r"The height 'h' at which the weight of a body will be the same as that at the same depth 'h' from the surface of the earth is (Radius of the earth is R and effect of the rotation of the earth is neglected)"),
  opts(r"R/2", r"\(\frac{\sqrt{5}R - R}{2}\)", r"\(\frac{\sqrt{5}}{2}R - R\)", r"\(\frac{\sqrt{3}R - R}{2}\)"),
  ["B"],
  p(r"\(\frac{GM}{(R + h)^2} = \frac{GM}{R^3}(R - h)\)",
    r"\(R^3 = (R + h)^2 (R - h)\)",
    r"\(= (R^2 + h^2 + 2hR)(R - h)\)",
    r"\(R^3 = R^3 + h^2R + 2hR^2 - R^2h - h^3 - 2h^2R\)",
    r"\(h^3 + h^2(2R - R) - R^2h = 0\)",
    r"\(h^3 + h^2R - R^2h = 0\)",
    r"\(h^2 + hR - R^2 = 0\)",
    r"\(h = \frac{-R \pm \sqrt{R^2 + 4(1)R^2}}{2}\)",
    r"\(= \frac{-R + \sqrt{5}R}{2}\)",
    r"\(= \frac{(\sqrt{5} - 1)}{2}R\)"))

at(11)

q(19, "Electrostatic Potential and Capacitance",
  p(r"A 10&mu;F capacitor is fully charged to a potential difference of 50 V. After removing the source voltage it is connected to an uncharged capacitor in parallel. Now the potential difference across them becomes 20 V. The capacitance of the second capacitor is :"),
  opts(r"10&mu;F", r"20&mu;F", r"30&mu;F", r"15&mu;F"),
  ["D"],
  p(r"\(V = \frac{C_1V_1 + C_2V_2}{C_1 + C_2}\)",
    r"\(20 = \frac{10 \times 50 + 0}{20 + C}\)",
    r"\(C = 15\ \mu\)F"),
  note="The printed working has '20 + C' where it should be '10 + C'; the value C = 15 uF is correct.")

q(20, "Alternating Current",
  p(r"An inductance coil has a reactance of 100&Omega;. When an AC signal of frequency 1000 Hz is applied to the coil, the applied voltage leads the current by 45&deg;. The self-inductance of the coil is :"),
  opts(r"\(5.5 \times 10^{-5}\) H", r"\(1.1 \times 10^{-2}\) H", r"\(6.7 \times 10^{-7}\) H", r"\(1.1 \times 10^{-1}\) H"),
  ["B"],
  p(r"\(\tan\theta = \frac{X_L}{R} = \tan 45^\circ\)",
    r"\(X_L = R\)",
    r"\(= 100 = \sqrt{X_L^2 + R^2}\)",
    r"\(100 = \sqrt{R^2 + R^2}\)",
    r"\(\sqrt{2}R = 100\)",
    r"\(R = 50\sqrt{2}\)",
    r"\(\therefore X_L = 50\sqrt{2}\)",
    r"\(L\omega = 50\sqrt{2}\)",
    r"\(L = \frac{50\sqrt{2}}{2\pi \times 1000} = \frac{25\sqrt{2}}{\pi}\) mH",
    r"\(= 1.1 \times 10^{-2}\) H"))

at(12)

q(21, "Work, Energy and Power",
  p(r"A particle of mass m is moving along the x-axis with initial velocity \(u\hat{i}\). It collides elastically with a particle of mass 10m at rest and then moves with half its initial kinetic energy (see figure). If \(\sin\theta_1 = \sqrt{n}\sin\theta_2\) then value of n is ________.",
    img(21, 12, (520, 335, 702, 425), "a particle of mass m moving right with velocity u towards a particle of mass 10 m at rest; after the collision m goes up at angle theta 1 above the original line and 10 m goes down at angle theta 2 below it")),
  [],
  {"value": 10, "tolerance": 0},
  p("From momentum conservation in perpendicular direction of initial motion.",
    r"\(mv_1\sin\theta_1 = 10mv_2\sin\theta_2\) ......(1)",
    r"Given that \(\left(\frac{1}{2}mu^2\right)\frac{1}{2} = \frac{1}{2}mv_1^2\) .......(2)",
    "From equation (1) &amp; (2)",
    r"\(\sin\theta_1 = \sqrt{10}\ \sin\theta_2\)",
    r"\(n = 10\)"))

q(22, "Waves",
  p(r"A wire of density \(9 \times 10^{-3}\) kg cm<sup>&minus;3</sup> is stretched between two clamps 1 m apart. The resulting strain in the wire is \(4.9 \times 10^{-4}\). The lowest frequency of the transverse vibrations in the wire (Young's modulus of wire \(Y = 9 \times 10^{10}\) Nm<sup>&minus;2</sup>), (to the nearest integer), ________"),
  [],
  {"value": 35, "tolerance": 0},
  p("Fundamental frequency in the string",
    r"\(f = \frac{1}{2\ell}\sqrt{\frac{T}{\mu}} = \frac{1}{2\ell}\sqrt{\frac{T}{\rho A}} = \frac{1}{2\ell}\frac{\sqrt{Y\Delta\ell}}{\rho\ell}\)",
    r"\(f = \frac{1}{2\ell}\sqrt{\frac{Y\Delta\ell}{\rho\ell}}\)  \(\left(\frac{\Delta\ell}{\ell} = 4.9 \times 10^{-4}\right)\)",
    r"\(= \frac{1}{2}\sqrt{\frac{9 \times 10^{10} \times 4.9 \times 10^{-4}}{9 \times 10^{-3} \times 10^{-6}}} = 35\)."))

at(13)

q(23, "System of Particles and Rotational Motion",
  p(r"A square shaped hole of side \(l = a/2\) is carved out at a distance \(d = a/2\) from the centre O of a uniform circular disk of radius a. If the distance of the centre of mass of the remaining portion from O is \(-\frac{a}{X}\), value of X (to the nearest integer) is :",
    img(23, 13, (512, 240, 712, 435), level=225, alt="a uniform circular disc of radius a with centre O and a small square hole of side l = a/2 whose centre is at distance d = a/2 from O along the horizontal")),
  [],
  {"value": 23, "tolerance": 0},
  p(img(23, 13, (210, 510, 490, 750), "the disc on X and Y axes with the square hole to the right of the origin, its sides a/2 and its centre a/2 from the origin"),
    r"\(X_a = \frac{Ax - A_1x_1}{A - A_1} = \frac{\pi a^2 \times 0 - \frac{a^2}{4} \times \frac{a}{2}}{\pi a^2 - \frac{a^2}{4}}\)",
    r"\(= \frac{-a^3/8}{\left(\pi - \frac{1}{4}\right)a^2} = \frac{-a}{2(4\pi - 1)} = \frac{-a}{8\pi - 2} = -\frac{a}{23}\)",
    r"\(x = 23\)"))

q(24, "Ray Optics and Optical Instruments",
  p(r"A light ray enters a solid glass sphere of refractive index \(\mu = \sqrt{3}\) at an angle of incidence 60&deg;. The ray is both reflected and refracted at the farther surface of the sphere. The angle (in degrees) between the reflected and refracted rays at this surface is ____________."),
  [],
  {"value": 90, "tolerance": 0},
  p(img(24, 14, (215, 160, 672, 446), "a ray entering a glass sphere of centre C at point S1 with 60 degrees to the horizontal diameter, refracting at angle r, reaching the far surface at S where it reflects at angle r' to the normal (CS) and refracts out at angle e; theta is the angle between the reflected and refracted rays at S"),
    r"Apply Snell's law at \(S_1\)",
    r"\(1\sin 60^\circ = \sqrt{3}\sin r\)",
    r"\(\sin r = \frac{1}{2}\)",
    r"\(r = 30^\circ\)",
    "from geometry",
    r"\(r' = 30^\circ\)",
    r"Again apply snell's law on \(S_2\)",
    r"\(\sqrt{3}\sin r' = 1\sin e\)",
    r"\(\frac{\sqrt{3}}{2} = \sin e\)",
    r"\(\therefore e = 60^\circ\)",
    "from geometry",
    r"\(r' + \theta + e = 180^\circ\)",
    r"\(\theta = 90^\circ\)"))

q(25, "Electrostatic Potential and Capacitance",
  p(r"An ideal cell of emf 10V is connected in circuit shown in figure. Each resistance is 2&Omega;. The potential difference (in V) across the capacitor when it is fully charged is ____________",
    img(25, 14, (510, 1045, 710, 1208), "a circuit with a 10 V cell, resistors R1, R2, R3, R4 and R5 of 2 ohm each and a capacitor C; R1 and C are in series along the top, R5 on the right, R2 vertical in the middle and R3 and R4 along the lower branch")),
  [],
  {"value": 8, "tolerance": 0},
  p(img(25, 15, (245, 135, 550, 315), "the redrawn circuit with 2 ohm resistors, the capacitor between A and B, the current i leaving the 10 V cell and splitting into i1 and i2"),
    r"\(i = \frac{10}{\frac{4}{3} + 2} = \frac{10 \times 3}{10} = 3\) Amp",
    r"\(i_1 = 2\) A &amp; \(i_2 = 1\) A",
    r"\(V_{AB} = 1 \times 2 + 3 \times 2 = 8\) V"))

paper.save()
