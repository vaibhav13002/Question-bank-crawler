"""3 Apr 2016 (offline, Code E), Physics (Q1-Q30), from Career Point's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2016-offline-phy")
q, img, at = paper.q, paper.img, paper.at

at(1)

q(1, "Units and Measurement",
  p(r"A student measures the time period of 100 oscillations of a simple pendulum four times. The data set is 90 s, 91 s, 95 s and 92 s. If the minimum division in the measuring clock is 1 s, then the reported mean time should be:"),
  opts(r"\(92 \pm 2\ \text{s}\)", r"\(92 \pm 5.0\ \text{s}\)", r"\(92 \pm 1.8\ \text{s}\)", r"\(92 \pm 3\ \text{s}\)"),
  ["A"],
  p("Time period of 100 oscillations",
    "90 sec, 91 sec, 95 sec, 92 sec",
    r"Mean value of time \(= \frac{90 + 91 + 95 + 92}{4}\)",
    r"\(t_m = 92\) sec",
    "<b>Absolute error</b>",
    r"\(|\Delta t_1| = |t_m - t_1| = 2\) sec",
    r"\(|\Delta t_2| = |t_m - t_2| = 1\) sec",
    r"\(|\Delta t_3| = |t_m - t_3| = 3\) sec",
    r"\(|\Delta t_4| = |t_m - t_4| = 0\) sec",
    "mean absolute error",
    r"\(\Delta t_{mean} = \frac{2 + 1 + 3 + 0}{4}\)",
    r"\(\Delta t_{mean} = 1.5\) sec \(\approx 2\)s",
    r"mean time \((92 \pm 2\) sec)"))

at(2)

q(2, "System of Particles and Rotational Motion",
  p(r"A particle of mass m is moving along side of a square of side 'a', with a uniform speed v in the x-y plane as shown in the figure:",
    img(2, 2, (440, 170, 780, 470), "a square ABCD of side a in the x-y plane with A at the lower left, B lower right, C upper right and D upper left; the particle moves with speed v along A to B, B to C, C to D and D to A; the line OA from the origin O, at 45 degrees to the x-axis, has length R"),
    r"Which of the following statements is <b>false</b> for the angular momentum \(\vec{L}\) about the origin ?"),
  opts(r"\(\vec{L} = -\frac{mv}{\sqrt{2}}R\,\hat{k}\) when the particle is moving from A to B",
       r"\(\vec{L} = mv\left[\frac{R}{\sqrt{2}} - a\right]\hat{k}\) when the particle is moving from C to D.",
       r"\(\vec{L} = mv\left[\frac{R}{\sqrt{2}} + a\right]\hat{k}\) when the particle is moving from B to C.",
       r"\(\vec{L} = \frac{mv}{\sqrt{2}}R\,\hat{k}\) when the particle is moving from D to A."),
  ["B", "D"],
  p("When particle move along AB",
    r"\(\vec{L} = mvr_\perp(-\hat{k})\)",
    r"\(\vec{L} = mg\frac{R}{\sqrt{2}}(-\hat{k})\)",
    "when particle move along C to D",
    r"\(\vec{L} = mvr_\perp(\hat{k})\)",
    r"\(\vec{L} = mv\left[\frac{R}{\sqrt{2}} + a\right](\hat{k})\)",
    "when particle move from B to C",
    r"\(\vec{L} = mvr_\perp(\hat{k}) = mv\left(\frac{R}{\sqrt{2}} + a\right)(\hat{k})\)",
    "when particle move from D to A",
    r"\(\vec{L} = mvr_\perp(-\hat{k}) = mv\frac{R}{\sqrt{2}}(-\hat{k})\)",
    "so (2) and (4) are false"),
  note="The source's answer is [2, 4]: both options 2 and 4 are false as printed, so both are accepted. The solution writes mg instead of mv in one line.")

at(3)

q(3, "Work, Energy and Power",
  p(r"A point particle of mass m, moves along the uniformly rough track PQR as shown in the figure. The coefficient of friction, between the particle and the rough track equals \(\mu\). The particle is released, from rest, from the point P and it comes to rest at a point R. The energies, lost by the ball, over the parts, PQ and QR, of the track, are equal to each other, and no energy is lost when particle changes direction from PQ to QR.",
    r"The values of the coefficient of friction \(\mu\) and the distance x(= QR), are, respectively close to:",
    img(3, 3, (440, 255, 780, 495), "an inclined track from P, at height h = 2 m above the horizontal surface, down to Q at 30 degrees to the horizontal, then the horizontal surface from Q to R")),
  opts("0.2 and 6.5 m", "0.2 and 3.5 m", "0.29 and 3.5 m", "0.29 and 6.5 m"),
  ["C"],
  p("From work-energy theorem",
    r"\(W_g + W_{f_1} + W_{f_2} = \Delta K\)",
    r"\(mgh + 2W = 0\) \([\because W_{f_1} = W_{f_2} = W]\)",
    r"\(W = -\frac{mgh}{2}\)",
    r"and \(W_{f_1} = -\frac{mgh}{2}\)",
    r"\(-\mu mg\cos 30^\circ(4) = -\frac{mgh}{2}\)",
    r"\(\mu = 0.29\)",
    r"and \(W_{f_2} = +\frac{mgh}{2}\)",
    r"\(-\mu mgx = -\frac{mgh}{2}\)",
    r"\(x = \frac{h}{2\mu} = 3.5\) m"),
  note="The solution's last step writes W_f2 = +mgh/2 (it should be negative); the answer is unaffected.")

q(4, "Work, Energy and Power",
  p(r"A person trying to lose weight by burning fat lifts a mass of 10 kg upto a height of 1 m 1000 times. Assume that the potential energy lost each time he lowers the mass is dissipated. How much fat will he use up considering the work done only when the weight is lifted up ? Fat supplies \(3.8 \times 10^7\) J of energy per kg which is converted to mechanical energy with a 20% efficiency rate. Take \(g = 9.8\ \text{ms}^{-2}\) :"),
  opts(r"\(2.45 \times 10^{-3}\) kg", r"\(6.45 \times 10^{-3}\) kg", r"\(9.89 \times 10^{-3}\) kg", r"\(12.89 \times 10^{-3}\) kg"),
  ["D"],
  p(r"PE \(= 1000 \times mgh\)",
    r"\(= 1000 \times 10 \times 9.8 \times 1\)",
    r"\(= 98000\) J",
    r"mechanical energy per unit mass \(= \frac{2}{100} \times 3.8 \times 10^7\)",
    r"\(= 7.6 \times 10^5\) J/kg",
    r"\(\therefore\) Fat burn \(= \frac{9800}{7.6 \times 10^5}\) kg",
    r"\(= 12.89 \times 10^{-3}\) kg"),
  note="The printed working has slips (20% written as 2/100, and 9800 instead of 98000); correctly 98000/(0.2 x 3.8e7) = 12.89e-3 kg, matching the answer.")

at(4)

q(5, "System of Particles and Rotational Motion",
  p(r"A roller is made by joining together two cones at their vertices O. It is kept on two rails AB and CD which are placed asymmetrically (see figure), with its axis perpendicular to CD and its centre O at the centre of line joining AB and CD (see figure). It is given a light push so that it starts rolling with its centre O moving parallel to CD in the direction shown. As it moves, the roller will tend to :",
    img(5, 4, (415, 555, 805, 830), "two cones joined at their vertices O, kept on rail AB (slanted) and rail CD (vertical line); an arrow at O points up, parallel to CD")),
  opts("turn left.", "turn right", "go straight", "turn left and right alternately."),
  ["A"],
  p(img(5, 5, (425, 175, 795, 455), "the roller with rails AB and CD; where the inner point of the cone touches rail AB, friction acts backwards (downwards) on it; O moves upwards"),
    "When this cone proceeds then on AB rail the inner point-will touch the rail whose velocity in forward direction which slip forward and friction acts in backward direction. Due to this friction the system turn left."))

at(5)

q(6, "Gravitation",
  p(r"A satellite is revolving in a circular orbit at a height 'h' from the earth's surface (radius of earth R; \(h \ll R\)). The minimum increases in its orbital velocity required, so that the satellite could escape from the earth's gravitational field, is close to : (Neglect the effect of atmosphere.)"),
  opts(r"\(\sqrt{2gR}\)", r"\(\sqrt{gR}\)", r"\(\sqrt{gR/2}\)", r"\(\sqrt{gR}(\sqrt{2} - 1)\)"),
  ["D"],
  p(r"Orbital velocity of a satellite revolving in a circular orbit at a height \((h \ll R)\)",
    r"\(v_0 = \sqrt{Rg}\)",
    "and the velocity required to escape is",
    r"\(v_e = \sqrt{2Rg}\)",
    "So increase in velocity",
    r"\(\Delta v = v_e - v_0 = (\sqrt{2} - 1)\sqrt{Rg}\)"))

q(7, "Thermal Properties of Matter",
  p(r"A pendulum clock loses 12 s a day if the temperature is \(40^\circ\)C and gains 4s a day if the temperature is \(20^\circ\)C. The temperature at which the clock will show correct time, and the co-efficient of linear expansion (\(\alpha\)) of the metal of the pendulum shaft are respectively :"),
  opts(r"\(25^\circ\)C; \(\alpha = 1.85 \times 10^{-5}/^\circ\)C", r"\(60^\circ\)C; \(\alpha = 1.85 \times 10^{-4}/^\circ\)C",
       r"\(30^\circ\)C; \(\alpha = 1.85 \times 10^{-3}/^\circ\)C", r"\(55^\circ\)C; \(\alpha = 1.85 \times 10^{-2}/^\circ\)C"),
  ["A"],
  p(r"Let at temperature \(\theta\), clock gives correct time",
    r"\(\Delta T = \left(\frac{1}{2}\alpha\Delta\theta\right)T,\quad T = 1\) day \(= 86400\)s",
    r"\(12 = \frac{1}{2}\alpha(40 - \theta)T\) ... (i)",
    r"\(4 = \frac{1}{2}\alpha(\theta - 20)T\) ...(ii)",
    r"\(\frac{12}{4} = \frac{40 - \theta}{\theta - 20}\)",
    r"\(3\theta - 60 = 40 - \theta\)",
    r"\(\theta = 25^\circ\)C",
    r"from (ii) \(4 = \frac{1}{2}\alpha(25 - 20) \times 86400\)",
    r"\(\alpha = \frac{8}{5 \times 86400} = 1.85 \times 10^{-5}/^\circ\)C"))

q(8, "Thermodynamics",
  p(r"An ideal gas undergoes a quasi static, reversible process in which its molar heat capacity C remains constant. If during this process the relation of pressure P and volume V is given by \(PV^n = \) constant, then n is given by (Here \(C_P\) and \(C_V\) are molar specific heat at constant pressure and constant volume, respectively):"),
  opts(r"\(n = \frac{C_P}{C_V}\)", r"\(n = \frac{C - C_P}{C - C_V}\)", r"\(n = \frac{C_P - C}{C - C_V}\)", r"\(n = \frac{C - C_V}{C - C_P}\)"),
  ["B"],
  p(r"\(C = C_V + \frac{PdV}{ndT} = \frac{R}{\gamma - 1} + \frac{R}{1 - n}\)",
    r"\(C = \frac{R}{\frac{C_P}{C_V} - 1} + \frac{R}{1 - n}\)",
    "on solving",
    r"\(n = \frac{C - C_P}{C - C_V}\)"))

at(6)

q(9, "Thermodynamics",
  p(r"'n' moles of an ideal gas undergoes a process A \(\to\) B as shown in the figure. The maximum temperature of the gas during the process will be:",
    img(9, 6, (480, 1110, 750, 1345), "a P-V diagram: a straight line from A (V0, 2P0) to B (2V0, P0)")),
  opts(r"\(\frac{9P_0V_0}{4nR}\)", r"\(\frac{3P_0V_0}{2nR}\)", r"\(\frac{9P_0V_0}{2nR}\)", r"\(\frac{9P_0V_0}{nR}\)"),
  ["A"],
  p(img(9, 7, (470, 280, 760, 520), "a P-V diagram: a straight line from A(V0, 2P0) to B(2V0, P0)"),
    r"\(P - 2P_0 = \frac{P_0 - 2P_0}{2V_0 - V_0}(V - V_0)\)",
    r"\(P = 2P_0 - \frac{P_0}{V_0}V + P_0\)",
    r"\(P = -\left(\frac{P_0}{V_0}\right)V + 3P_0\)",
    r"\(\frac{nRT}{V} = -\left(\frac{P_0}{V_0}\right)V + 3P_0\)",
    r"\(T = \frac{1}{nR}\left[-\frac{P_0}{V_0}V^2 + 3P_0V\right]\)",
    r"for \(T_{max}\), \(\frac{dT}{dV} = 0\)",
    r"\(\frac{1}{nR}\left[-\frac{2P_0}{V_0}V + 3P_0\right] = 0\)",
    r"\(V = \frac{3}{2}V_0\)",
    r"\(\therefore T_{max} = \frac{1}{nR}\left[-\frac{P_0}{V_0} \times \left(\frac{3}{2}V_0\right)^2 + 3P_0 \times \frac{3}{2}V_0\right]\)",
    r"\(= \frac{1}{nR}\left[-\frac{9}{4}P_0V_0 + \frac{9}{2}P_0V_0\right] = \frac{9P_0V_0}{4nR}\)"))

at(8)

q(10, "Oscillations",
  p(r"A particle performs simple harmonic motion with amplitude A. Its speed is trebled at the instant that it is at a distance \(\frac{2A}{3}\) from equilibrium position. The new amplitude of the motion is:"),
  opts(r"\(\frac{A}{3}\sqrt{41}\)", r"\(3A\)", r"\(A\sqrt{3}\)", r"\(\frac{7A}{3}\)"),
  ["D"],
  p("Velocity at any position is given by",
    r"\(v = \omega\sqrt{A^2 - x^2}\)",
    r"at \(x = \frac{2A}{3}\)",
    r"\(v = \omega\sqrt{A^2 - \frac{4A^2}{9}} \Rightarrow v = \frac{\sqrt{5}}{3}A\omega\)",
    r"if speed at \(x = \frac{2A}{3}\) is tripled i.e.",
    r"\(v' = 3v = \sqrt{5}\,A\omega\)",
    r"So new amplitude \(A'\) is",
    r"\(v' = \omega\sqrt{A'^2 - \left(\frac{4A}{3}\right)^2}\)",
    r"\(\sqrt{5}\,A\omega = \omega\sqrt{A'^2 - \frac{4A^2}{9}}\)",
    r"\(A' = \frac{7A}{3}\)"),
  note="The solution writes (4A/3)^2 where it should be (2A/3)^2 (the same as the 4A^2/9 on the next line); the answer is unaffected.")

q(11, "Waves",
  p(r"A uniform string of length 20m is suspended from a rigid support. A short wave pulse is introduced at its lowest end. It starts moving up the string. The time taken to reach the support is: (take \(g = 10\ \text{ms}^{-2}\))"),
  opts(r"\(2\pi\sqrt{2}\) s", "2 s", r"\(2\sqrt{2}\) s", r"\(\sqrt{2}\) s"),
  ["C"],
  p(img(11, 9, (560, 115, 700, 375), "a uniform string hanging from a rigid support; at a distance x from the lower end the tension is T and the pulse moves up with speed V"),
    r"Let \(m \to\) mass/length",
    r"\(T = (xm)g\)",
    r"\(V = \sqrt{\frac{T}{m}} = \sqrt{\frac{(xm)g}{m}} = \sqrt{gx}\)",
    r"\(a = \frac{VdV}{dx} = \sqrt{gx}\,\frac{d}{dx}\sqrt{gx} = \sqrt{gx} \times \sqrt{g} \times \frac{1}{2\sqrt{x}}\)",
    r"\(a = \frac{g}{2} = \) constant",
    r"\(\therefore \ell = \frac{1}{2}at^2\)",
    r"\(t = \sqrt{\frac{2\ell}{a}} = \sqrt{\frac{2\ell}{g/2}} = 2\sqrt{\frac{20}{10}} = 2\sqrt{2}\) s"))

at(9)

q(12, "Electric Charges and Fields",
  p(r"The region between two concentric spheres of radii 'a' and 'b', respectively (see figure), has volume charge density \(\rho = \frac{A}{r}\), where A is a constant and r is the distance from the centre. At the centre of the spheres is a point charge Q. The value of A such that the electric field in the region between the spheres will be constant, is",
    img(12, 9, (530, 855, 695, 975), "two concentric circles around a point charge Q at the centre, the inner of radius a and the outer of radius b")),
  opts(r"\(\frac{Q}{2\pi a^2}\)", r"\(\frac{Q}{2\pi(b^2 - a^2)}\)", r"\(\frac{2Q}{\pi(a^2 - b^2)}\)", r"\(\frac{2Q}{\pi a^2}\)"),
  ["A"],
  p(r"\(\oint \vec{E}\cdot d\vec{S} = \frac{q_{in}}{\epsilon_0}\)",
    img(12, 9, (590, 1190, 780, 1360), "the shaded spherical shell between radius a and radius b, charge Q at the centre, a point A at distance r from the centre with density rho"),
    r"\(E \cdot 4\pi r^2 = \frac{Q + \int_{r=a}^{r}\rho dV}{\epsilon_0}\)",
    r"\(E \cdot 4\pi r^2 = \frac{Q + \int_a^r \frac{A}{r}4\pi r^2 dr}{\epsilon_0}\)",
    r"\(E = \frac{1}{4\pi\epsilon_0 r^2}\left[Q + 4\pi A\left(\frac{r^2 - a^2}{2}\right)\right]\)",
    r"\(E = \frac{1}{4\pi\epsilon_0 r^2}[Q + 2\pi A(r^2 - a^2)]\)",
    r"\(E = \frac{Q}{4\pi\epsilon_0 r^2} + \frac{A(r^2 - a^2)}{2\epsilon_0 r^2} = \frac{Q}{4\pi\epsilon_0 r^2} + \frac{A}{2\epsilon_0} - \frac{Aa^2}{2\epsilon_0 r^2}\)",
    r"\(\because E = \) constant",
    r"\(\therefore E \to\) Independent of r",
    r"\(\therefore \frac{Q}{4\pi\epsilon_0 r^2} = \frac{Aa^2}{2\epsilon_0 r^2}\)",
    r"\(A = \frac{Q}{2\pi a^2}\)"))

at(10)

q(13, "Electrostatic Potential and Capacitance",
  p(r"A combination of capacitors is set up as shown in the figure. The magnitude of the electric field, due to a point charge Q (having a charge equal to the sum of the charges on the \(4\ \mu\)F and \(9\ \mu\)F capacitors), at a point distant 30 m from it, would equal",
    img(13, 10, (475, 635, 745, 880), "a circuit with an 8 V battery: a 4 microfarad capacitor in series with a parallel pair of 3 microfarad and 9 microfarad capacitors, and this branch in parallel with a 2 microfarad capacitor")),
  opts("240 N/C", "360 N/C", "420 N/C", "480 N/C"),
  ["C"],
  p(img(13, 10, (250, 1090, 690, 1300), "the circuit split in two: the 4 microfarad capacitor (charge q) in series with the parallel 3 microfarad (q2) and 9 microfarad (q1) capacitors across 8 V, plus the 2 microfarad capacitor alone across 8 V"),
    r"\(q = C_{eq}V = \left(\frac{4 \times 12}{4 + 12}\right) \times 8 = 24\ \mu\text{C}\)",
    r"\(q_1 = \frac{9}{9 + 3} \times 24\ \mu\text{C} = 18\ \mu\text{C}\)",
    r"\(\therefore Q = q + q_1 = 24 + 18 = 42\ \mu\text{C}\)",
    r"\(E = \frac{KQ}{r^2} = \frac{9 \times 10^9 \times 42 \times 10^{-6}}{(30)^2} = 420\) N/C"))

at(11)

q(14, "Current Electricity",
  p(r"The temperature dependence of resistances of Cu and undoped Si in the temperature range 300-400 K, is best described by"),
  opts("Linear increase for Cu, linear increase for Si", "Linear increase for Cu, exponential increase for Si",
       "Linear increase for Cu, exponential decrease for Si", "Linear decrease for Cu, linear decrease for Si"),
  ["C"],
  p("Cu is metal, its resistance increases linearly on increasing temperature, where as Si is semiconductor which resistance decreases exponentially on increasing temperature."))

q(15, "Moving Charges and Magnetism",
  p(r"Two identical wires A and B, each of length '\(\ell\)', carry the same current I. Wire A is bent into a circle of radius R and wire B is bent to form a square of side 'a'. If \(B_A\) and \(B_B\) are the values of magnetic field at the centres of the circle and square respectively, then the ratio \(\frac{B_A}{B_B}\) is"),
  opts(r"\(\frac{\pi^2}{8}\)", r"\(\frac{\pi^2}{16\sqrt{2}}\)", r"\(\frac{\pi^2}{16}\)", r"\(\frac{\pi^2}{8\sqrt{2}}\)"),
  ["D"],
  p(img(15, 11, (250, 1020, 780, 1240), "left: a circular loop A of radius R carrying current I with centre B1; right: a square loop B of side a carrying current I with centre B2, at perpendicular distance r from a side, the side subtending 45 degrees above and below"),
    r"\(\ell = 2\pi R\)",
    r"\(R = \frac{\ell}{2\pi}\)",
    r"\(\ell = 4a\)",
    r"\(a = \frac{\ell}{4}\)",
    r"\(B_1 = \frac{\mu_0 I}{2R} = \frac{\mu_0 I}{2 \times \frac{\ell}{2\pi}} = \frac{\mu_0\pi I}{\ell}\)",
    r"\(B_2 = \frac{\mu_0 I}{4\pi r}[\sin\alpha + \sin\beta] \times 4 = \frac{\mu_0 I}{4\pi\frac{a}{2}}[\sin 45^\circ + \sin 45^\circ] \times 4\)",
    r"\(= 2\sqrt{2}\frac{\mu_0 I}{\pi a} = 2\sqrt{2}\frac{\mu_0 I}{\frac{\pi\ell}{4}} = 8\sqrt{2}\frac{\mu_0 I}{\pi\ell}\)",
    r"\(\frac{B_1}{B_2} = \frac{\frac{\mu_0\pi I}{\ell}}{8\sqrt{2}\frac{\mu_0 I}{\pi\ell}} = \frac{\pi^2}{8\sqrt{2}}\)"))

at(12)

q(16, "Magnetism and Matter",
  p(r"Hysteresis loops for two magnetic materials A and B are given below :",
    img(16, 12, (410, 595, 815, 780), "two B-H hysteresis loops: (A) a wide, tall rectangular loop; (B) a narrow, thin loop"),
    r"These materials are used to make magnets for electric generators, transformer core and electromagnet core. Then it is proper to use"),
  opts("A for electric generators and transformers", "A for electromagnets and B for electric generators",
       "A for transformers and B for electric generators", "B for electromagnets and transformers"),
  ["D"],
  p(r"fig. A \(\to\) Hard magnetic material",
    r"fig. B \(\to\) soft magnetic material",
    "Transformer core and electromagnets are made by soft magnetic materials, which are easy to magnetise and demagnetise where as for electric generators we use hard magnetic materials."))

q(17, "Alternating Current",
  p(r"An arc lamp requires a direct current of 10 A at 80 V to function. If it is connected to a 220 V (rms), 50 Hz AC supply, the series inductor needed for it to work is close to"),
  opts("80 H", "0.08 H", "0.044 H", "0.065 H"),
  ["D"],
  p(img(17, 13, (250, 125, 530, 375), "a series circuit of a lamp R and an inductor L connected to a 220 V, 50 Hz AC source"),
    r"Resistance of lamp \(R = \frac{V}{i} = \frac{80}{10} = 8\ \Omega\)",
    r"\(V_R = 80\)",
    r"\(iR = 80\)",
    r"\(\left(\frac{220}{\sqrt{R^2 + X_L^2}}\right)R = 80\)",
    r"\(\sqrt{R^2 + X_L^2} = \frac{11}{4}R\)",
    r"\(R^2 + X_L^2 = \frac{121}{16}R^2\)",
    r"\(X_L^2 = \frac{105}{16}R^2 = \frac{105}{16} \times 8^2\)",
    r"\(X_L^2 = 420\)",
    r"\(X_L = 20.5\)",
    r"\(2\pi fL = 20.5\)",
    r"\(2 \times 3.14 \times 50\,L = 20.5\)",
    r"\(L = 0.065\) H"))

at(13)

q(18, "Electromagnetic Waves",
  p(r"Arrange the following electromagnetic radiations per quantum in the order of increasing energy :",
    "A : Blue light", "B : Yellow light", "C : X-ray", "D : Radiowave"),
  opts("D, B, A, C", "A, B, D, C", "C, A, B, D", "B, A, D, C"),
  ["A"],
  p("D, B, A, C"))

q(19, "Ray Optics and Optical Instruments",
  p(r"An observer looks at a distant tree of height 10 m with a telescope of magnifying power of 20. To the observer the tree appears :"),
  opts("10 times taller", "10 times nearer", "20 times taller", "20 times nearer"),
  ["D"],
  p("Telescope provides angular magnification i.e. angle formed by image is more than that of object and it forms image closer to the instrument so angle formed by image is increased.",
    "Hence Ans.(4)", "i.e., 20 times nearer"))

at(14)

q(20, "Wave Optics",
  p(r"The box of a pin hole camera, of length L, has a hole of radius \(a\). It is assumed that when the hole is illuminated by a parallel beam of light of wavelength \(\lambda\) the spread of the spot (obtained on the opposite wall of the camera) is the sum of its geometrical spread and the spread due to diffraction. The spot would then have its minimum size (say \(b_{min}\)) when :"),
  opts(r"\(a = \frac{\lambda^2}{L}\) and \(b_{min} = \left(\frac{2\lambda^2}{L}\right)\)", r"\(a = \sqrt{\lambda L}\) and \(b_{min} = \left(\frac{2\lambda^2}{L}\right)\)",
       r"\(a = \sqrt{\lambda L}\) and \(b_{min} = \sqrt{4\lambda L}\)", r"\(a = \frac{\lambda^2}{L}\) and \(b_{min} = \sqrt{4\lambda L}\)"),
  ["C"],
  p(r"Width of CM \(= \frac{2D\lambda}{a}\)",
    r"\(= \frac{2L\lambda}{a} = \frac{2L\lambda}{\sqrt{\lambda L}}\)",
    r"\(= \sqrt{4\lambda L}\)"))

q(21, "Dual Nature of Radiation and Matter",
  p(r"Radiation of wavelength \(\lambda\), is incident on a photocell. The fastest emitted electron has speed v. If the wavelength is changed to \(\frac{3\lambda}{4}\), the speed of the fastest emitted electron will be :"),
  opts(r"\(\gt v\left(\frac{4}{3}\right)^{\frac{1}{2}}\)", r"\(\lt v\left(\frac{4}{3}\right)^{\frac{1}{2}}\)",
       r"\(= v\left(\frac{4}{3}\right)^{\frac{1}{2}}\)", r"\(= v\left(\frac{3}{4}\right)^{\frac{1}{2}}\)"),
  ["A"],
  p(r"\(\frac{1}{2}mv^2 = \frac{hc}{\lambda} - \phi\) .... (i)",
    r"\(\frac{1}{2}m(v')^2 = \frac{hc}{\frac{3\lambda}{4}} - \phi\)",
    r"\(\frac{1}{2}m(v')^2 = \frac{4}{3}\frac{hc}{\lambda} - \phi\)",
    r"\(\frac{1}{2}m(v')^2 = \frac{4}{3}\left(\frac{1}{2}mv^2 + \phi\right) - \phi\)",
    r"\(\frac{1}{2}m(v')^2 = \frac{4}{3}\left(\frac{1}{2}mv^2\right) + \frac{\phi}{3}\)",
    r"\(\frac{1}{2}m(v')^2 \gt \frac{4}{3}\left(\frac{1}{2}mv^2\right)\)",
    r"\(\therefore v' \gt \sqrt{\frac{4}{3}}v\)"))

at(15)

q(22, "Nuclei",
  p(r"Half-lives of two radioactive elements A and B are 20 minutes and 40 minutes, respectively. Initially, the samples have equal number of nuclei. After 80 minutes, the ratio of decayed numbers of A and B nuclei will be :"),
  opts("1 : 16", "4 : 1", "1 : 4", "5 : 4"),
  ["D"],
  p(r"A (\(T_{1/2} = 20\) min): \(N_0 \to \frac{N_0}{2} \to \frac{N_0}{4} \to \frac{N_0}{8} \to \frac{N_0}{16}\)",
    r"B (\(T_{1/2} = 40\) min.): \(N_0 \to \frac{N_0}{2} \to \frac{N_0}{4}\)",
    r"No of decayed nuclei of A \(= N_0 - \frac{N_0}{16} = \frac{15N_0}{16}\)",
    r"No of decayed nuclei of B \(= N_0 - \frac{N_0}{4} = \frac{3N_0}{4}\)",
    r"Ratio of decayed Nuclei \(= \frac{15N_0}{16} \Big/ \frac{3N_0}{4} = \frac{5}{4}\)"))

at(16)

q(23, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p(r"If a, b, c, d are inputs to a gate and x is its output, then, as per the following time graph, the gate is :",
    img(23, 16, (180, 132, 580, 420), "time graphs of the inputs d, c, b, a and the output x: x goes high at the first rise of d and stays high")),
  opts("NOT", "AND", "OR", "NAND"),
  ["C"],
  p("If one of the inputs is high then output will be high in OR gate."))

q(24, "Electromagnetic Waves",
  p("Choose the correct statement :"),
  opts("In amplitude modulation the amplitude of the high frequency carrier wave is made to vary in proportion to the amplitude of the audio signal",
       "In amplitude modulation the frequency of the high frequency carrier wave is made to vary in proportion to the amplitude of the audio signal",
       "In frequency modulation the amplitude of the high frequency carrier wave is made to vary in proportion to the amplitude of the audio signal",
       "In frequency modulation the amplitude of the high frequency carrier wave is made to vary in proportion to the frequency of the audio signal"),
  ["A"],
  p("(1) is correct but language of this option is not upto the mark."))

at(16)

q(25, "Experimental Skills",
  p(r"A screw gauge with a pitch of 0.5 mm and a circular scale with 50 divisions is used to measure the thickness of a thin sheet of Aluminium. Before starting the measurement, it is found that when the two jaws of the screw gauge are brought in contact, the \(45^{th}\) division coincides with the main scale line and that the zero of the main scale is barely visible. What is the thickness of the sheet if the main scale reading is 0.5 mm and the \(25^{th}\) division coincides the main scale line ?"),
  opts("0.75 mm", "0.80 mm", "0.70 mm", "0.50 mm"),
  ["B"],
  p(r"\(LC = \frac{\text{pitch}}{\text{no. of div. on circular scale}}\)",
    r"\(= \frac{0.5\ \text{mm}}{50} = 0.01\) mm",
    r"Zero error \(e = N \times LC = 5 \times 0.01\)",
    r"\(= 0.05\) mm",
    "True reading = observed reading + e",
    r"\(= LSR + CSR + e\)",
    r"\(= 0.5\ \text{mm} + 25 \times 0.01 + 0.05\)",
    r"\(= 0.75 + 0.05 = 0.80\) mm"))

at(17)

q(26, "Waves",
  p(r"A pipe open at both ends has a fundamental frequency \(f\) in air. The pipe is dipped vertically in water so that half of it is in water. The fundamental frequency of the air column is now :"),
  opts(r"\(\frac{f}{2}\)", r"\(\frac{3f}{4}\)", r"\(2f\)", r"\(f\)"),
  ["D"],
  p(img(26, 17, (185, 770, 640, 1175), "left: the standing wave in a pipe of length l open at both ends, with antinodes A at the ends and a node N in the middle; below: the pipe dipped in water so that the air column has length l/2, with a node N at the water surface and an antinode A at the open end"),
    r"\(\ell = \frac{\lambda}{4} + \frac{\lambda}{4} = \frac{\lambda}{2}\)",
    r"\(\lambda = 2\ell\)",
    r"\(f = \frac{v}{\lambda} = \frac{v}{2\ell}\)",
    r"\(\frac{\ell}{2} = \frac{\lambda}{4} \Rightarrow \lambda = 2\ell\)",
    r"\(\therefore f' = \frac{v}{\lambda} = \frac{v}{2\ell} = f\)"))

q(27, "Moving Charges and Magnetism",
  p(r"A galvanometer having a coil resistance of \(100\ \Omega\) gives a full scale deflection, when a current of 1 mA is passed through it. The value of the resistance which can convert this galvanometer into ammeter giving a full scale deflection for a current of 10 A, is :"),
  opts(r"\(0.01\ \Omega\)", r"\(2\ \Omega\)", r"\(0.1\ \Omega\)", r"\(3\ \Omega\)"),
  ["A"],
  p(r"\(G = 100\ \Omega\)",
    r"\(i_g = 1\ \text{mA} = 10^{-3}\) A",
    r"\(i = 10\) A",
    r"\(s = ?\)",
    r"\(s = \frac{i_g \times G}{i - i_g}\)",
    r"\(= \frac{10^{-3} \times 100}{10 - 10^{-3}}\)",
    r"\(= \frac{10^{-3} \times 100}{10}\)",
    r"\(= 10^{-2}\ \Omega\)"))

at(18)

q(28, "Ray Optics and Optical Instruments",
  p(r"In an experiment for determination of refractive index of glass of a prism by \(i - \delta\), plot, it was found that a ray incident at angle \(35^\circ\), suffers a deviation of \(40^\circ\) and that it emerges at angle \(79^\circ\). In that case which of the following is closest to the maximum possible value of the refractive index ?"),
  opts("1.5", "1.6", "1.7", "1.8"),
  ["A"],
  p(r"\(i = 35^\circ\)",
    r"\(\delta = 40^\circ\)",
    r"\(e = 79^\circ\)",
    r"\(A = ?\)",
    r"\(\delta = i + e - A\)",
    r"\(40^\circ = 35^\circ + 79^\circ - A\)",
    r"\(A = 35^\circ + 79^\circ - 40^\circ\)",
    r"\(A = 74^\circ\)",
    img(28, 18, (185, 1060, 430, 1245), "a graph of deviation delta against angle of incidence i: a U-shaped curve with delta = 40 degrees at i = 35 degrees and at i = 79 degrees, and the minimum between them"),
    r"\(\mu = \frac{\sin\left(\frac{\delta_m + A}{2}\right)}{\sin\frac{A}{2}}\)",
    r"\(\mu = \frac{\sin\left(\frac{74^\circ + \delta_m}{2}\right)}{\sin 37^\circ}\)",
    r"\(\mu = \frac{5}{3}\sin\left(37^\circ + \frac{\delta_m}{2}\right)\)",
    r"\(\mu \lt \frac{5}{3}\sin 57^\circ \lt \frac{5}{3}\sin 60^\circ\)",
    r"\(\mu \lt \frac{5}{2\sqrt{3}} \Rightarrow \mu \lt 1.44\)",
    "So the maximum possible value is just under 1.44 (about 1.4), and of the options 1.5 is the closest to it."),
  key="Verified on review (Career Point key: option 1)",
  note="The solution's bound mu < 1.44 looked like it contradicted the answer, but the question asks which option is closest to the maximum possible value: with A = 74 degrees and delta_m < 40 degrees, mu < sin 57 / sin 37 = 1.39, and 1.5 is the closest option. A concluding line was added.")

at(19)

q(29, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p(r"Identify the semiconductor devices whose characteristics are given below, in the order (a), (b), (c), (d) :",
    img(29, 19, (180, 452, 965, 800), "four graphs: (a) I-V curve rising steeply for positive V, almost zero for negative V; (b) I-V curve rising for positive V and with a sharp large negative current at a large negative V; (c) I-V curves in the dark and illuminated, the illuminated one shifted into the negative-current region; (d) resistance falling linearly with intensity of light")),
  opts("Simple diode, Zener diode, Solar cell, Light dependent resistance", "Zener diode, Simple diode, Light dependent resistance, Solar cell",
       "Solar cell, Light dependent resistance, Zener diode, Simple diode", "Zener diode, Solar cell, Simple diode, Light dependent resistance"),
  ["A"],
  p("By theory"))

q(30, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p(r"For a common emitter configuration, if \(\alpha\) and \(\beta\) have their usual meanings, the incorrect relationship between \(\alpha\) and \(\beta\) is :"),
  opts(r"\(\frac{1}{\alpha} = \frac{1}{\beta} + 1\)", r"\(\alpha = \frac{\beta}{1 - \beta}\)", r"\(\alpha = \frac{\beta}{1 + \beta}\)", r"\(\alpha = \frac{\beta^2}{1 + \beta^2}\)"),
  ["B", "D"],
  p(r"\(\frac{1}{\alpha} = \frac{1}{\beta} + 1\)",
    r"or \(\alpha = \frac{\beta}{1 + \beta}\)"),
  note="The source's answer is [2, 4]: options 2 and 4 are both incorrect relationships, so both are accepted.")

paper.save()
