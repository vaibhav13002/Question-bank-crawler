"""4 Sep 2020 Shift 1, Physics (Q1-Q25 as printed), from Resonance's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2020-09-04-s1-phy")
q, img, at = paper.q, paper.img, paper.at

at(3)

q(1, "Magnetism and Matter",
  p(r"A small bar magnet is placed with its axis at \(30^\circ\) with an external magnetic field of 0.06 T experiences a torque of 0.018 Nm. The minimum work required to rotate it from its stable to unstable equilibrium position is:"),
  opts(r"\(9.2 \times 10^{-3}\) J", r"\(11.7 \times 10^{-3}\) J", r"\(6.4 \times 10^{-2}\) J", r"\(7.2 \times 10^{-2}\) J"),
  ["D"],
  p(r"\(\tau = MB\sin\theta = 0.018\)",
    r"\(M = \frac{0.018}{B\sin\theta} = \frac{0.018}{0.06 \times 0.5} = 0.6\ \mathrm{A\text{-}m^2}\)",
    r"\(\omega = \Delta U = U_f - U_i\)",
    r"\(= -MB\cos 180^\circ - (-MB\cos 0^\circ)\)",
    r"\(= 2MB\)",
    r"\(= 2 \times 0.6 \times 0.06\)",
    r"\(= 0.072\) J"))

q(2, "Gravitation",
  p(r"On the x-axis and at a distance x from the origin, the gravitational field due to a mass distribution is given by \(\frac{Ax}{(x^2 + a^2)^{3/2}}\) in the x-direction. The magnitude of the gravitational potential on the x-axis at a distance x, taking its value to be zero at infinity is:"),
  opts(r"\(\frac{A}{(x^2 + a^2)^{3/2}}\)", r"\(A(x^2 + a^2)^{3/2}\)", r"\(A(x^2 + a^2)^{1/2}\)", r"\(\frac{A}{(x^2 + a^2)^{1/2}}\)"),
  ["D"],
  p(r"\(V_x = -\int_{\infty}^{x} \frac{Ax}{(a^2 + x^2)^{3/2}}(-dx)\)",
    r"\(V_x = -\frac{A}{\sqrt{a^2 + x^2}}\)"))

at(4)

q(3, "Electric Charges and Fields",
  p(r"Two charged thin infinite plane sheets of uniform charge density \(\sigma_+\) and \(\sigma_-\), where \(|\sigma_+| \gt |\sigma_-|\), intersect at the right angle. Which of the following best represents the electric field lines for the system:"),
  opts(img(3, 4, (243, 225, 425, 405), "electric field lines for the two perpendicular sheets: a narrow diamond-shaped set of nested lines around the crossing point, pointing down towards the sheet marked sigma minus at the top and with the sigma plus sheet along the right"),
       img(3, 4, (649, 205, 870, 405), "electric field lines for the two perpendicular sheets: a wide diamond-shaped set of nested lines around the crossing point, with the arrows directed inward and down towards the crossing, the sigma minus sheet at the top and the sigma plus sheet to the right"),
       img(3, 4, (243, 400, 460, 612), "electric field lines drawn as nested ellipses around the crossing point of the two sheets, with the sigma minus sheet at the top and the sigma plus sheet to the right"),
       img(3, 4, (649, 405, 870, 612), "electric field lines drawn as nested circles around the crossing point of the two sheets, with the sigma minus sheet at the top and the sigma plus sheet to the right")),
  ["B"],
  p(r"The electric field intensity due to each uniformly charged infinite plane is uniform. The electric field intensity at points A, B, C and D due to plane 1, plane 2 and both planes are given by \(E_1\), \(E_2\) and E as shown in figure 1. Hence the electric lines of forces are as given in figure 2."))

q(4, "Wave Optics",
  p(r"A beam of plane polarised light of large cross-sectional area and uniform intensity of 3.3 Wm<sup>&minus;2</sup> falls normally on a polariser (cross sectional area \(3 \times 10^{-4}\) m<sup>2</sup>) which rotates about its axis with an angular speed of 31.4 rad/s. The energy of light passing through the polariser per revolution, is close to:"),
  opts(r"\(1.0 \times 10^{-4}\) J", r"\(5.0 \times 10^{-4}\) J", r"\(1.0 \times 10^{-5}\) J", r"\(1.5 \times 10^{-4}\) J"),
  ["A"],
  p(img(4, 4, (440, 990, 780, 1210), "the plane of polarisation at angle theta to the vertical axis, with the transmitted intensity I0 cos squared theta A marked along the horizontal axis"),
    r"Average energy \(= I_0 A \langle \cos^2\theta \rangle\)",
    r"\(= \frac{3.3 \times 3 \times 10^{-4}}{2} = \frac{9.9}{2} \times 10^{-4} = 4.95 \times 10^{-4}\)"),
  note="The printed working stops at the average power, 4.95 x 10^-4 W. Multiplying by the period of one revolution, 2π/31.4 = 0.2 s, gives about 1.0 x 10^-4 J, option (1).")

at(5)

q(5, "Electromagnetic Waves",
  p("Choose the correct option relating wavelengths of different parts of electromagnetic wave spectrum:"),
  opts(r"\(\lambda_{\text{radio waves}} \gt \lambda_{\text{micro waves}} \gt \lambda_{\text{visible}} \gt \lambda_{\text{x-rays}}\)",
       r"\(\lambda_{\text{visible}} \lt \lambda_{\text{micro waves}} \lt \lambda_{\text{radio waves}} \lt \lambda_{\text{x-rays}}\)",
       r"\(\lambda_{\text{visible}} \gt \lambda_{\text{x-rays}} \gt \lambda_{\text{radio waves}} \gt \lambda_{\text{micro waves}}\)",
       r"\(\lambda_{\text{x-rays}} \lt \lambda_{\text{micro waves}} \lt \lambda_{\text{radio waves}} \lt \lambda_{\text{visible}}\)"),
  ["A"],
  p("Theory based"))

q(6, "Work, Energy and Power",
  p(r"Blocks of masses m, 2m, 4m and 8m are arranged in a line of a frictionless floor. Another block of mass m, moving with speed \(\upsilon\) along the same line (see figure) collides with mass m in perfectly inelastic manner. All the subsequent collisions are also perfectly inelastic. By the time the last block of mass 8m starts moving the total energy loss is p% of the original energy. Value of 'p' is close to :",
    img(6, 5, (390, 470, 832, 565), "blocks of masses m, m, 2m, 4m and 8m in a line on a floor, with the first block moving to the right with speed v")),
  opts("87", "37", "77", "94"),
  ["D"],
  p(r"Inelastic collision",
    r"\(mv = 16mv'\)",
    r"\(v' = \frac{v}{16}\)",
    r"\(\Delta K_{\text{loss}} = \frac{1}{2}mv^2 - \frac{1}{2}(16m)\left(\frac{v}{16}\right)^2\)",
    r"\(= \frac{1}{2}mv^2 - \frac{1}{2}m\frac{v^2}{16}\)",
    r"\(= \frac{1}{2}mv^2\left(\frac{15}{16}\right)\)",
    r"\(\%\ \Delta K_{\text{loss}} = \frac{\frac{1}{2}mv^2\left(\frac{15}{16}\right)}{\frac{1}{2}mv^2} \times 100 = \frac{15}{16} \times 100 = 93.75\%\)"))

at(6)

q(7, "Dual Nature of Radiation and Matter",
  p(r"A particle of mass \(m_A = \frac{m}{2}\) moving along the x-axis with velocity \(v_0\) collides elastically with another particle B at rest having mass \(m_B = \frac{m}{3}\). If both the particles move along the x-axis after the collision, the change \(\Delta\lambda\) in the wavelength of the particle A, in terms of its de-Broglie wavelength (\(\lambda_0\)) before the collision is :"),
  opts(r"\(\Delta\lambda = 2\lambda_0\)", r"\(\Delta\lambda = 4\lambda_0\)", r"\(\Delta\lambda = \frac{3}{2}\lambda_0\)", r"\(\Delta\lambda = \frac{5}{2}\lambda_0\)"),
  ["B"],
  p(r"Particle A of mass \(\frac{m}{2}\) moving with v hits particle B of mass \(\frac{m}{3}\) at rest; after the collision they move with \(V_1\) and \(V_2\).",
    r"\(v_1 = \frac{2(m/3)\,0}{\frac{m}{2} + \frac{m}{3}} + \frac{\left(\frac{m}{2} - \frac{m}{3}\right)v}{\frac{m}{2} + \frac{m}{3}} = \frac{v}{5}\)",
    r"For particle A,",
    r"Initial de-Broglie wavelength",
    r"\(\lambda_0 = \frac{h}{\frac{m}{2}v} = \frac{2h}{mv}\)",
    r"Final de-Broglie wavelength after collision.",
    r"\(\lambda_1 = \frac{h}{\frac{m}{2}\cdot\frac{v}{5}} = \frac{10h}{mv} = 5\lambda_0\)",
    r"Change in de-Broglie wavelength \(\Delta\lambda = \lambda_1 - \lambda_0 = 4\lambda_0\)"))

q(8, "Current Electricity",
  p(r"A battery of 3.0 V is connected to a resistor dissipating 0.5 W of power. If the terminal voltage of the battery is 2.5 V, the power dissipated within the internal resistance is :"),
  opts("0.125 W", "0.50 W", "0.10 W", "0.072 W"),
  ["C"],
  p(r"\(E = 3\) V",
    r"\(V_R = 2.5\) V",
    r"By KVL",
    r"\(V_r + V_R = E\)",
    r"\(V_r + 2.5 = 3\)",
    r"\(V_r = 0.5\)",
    r"\(\frac{V_R}{V_r} = \frac{IR}{Ir} = \frac{2.5}{0.5} = 5\) \(\quad\ldots(1)\)",
    r"\(\frac{R}{r} = 5\)",
    r"\(\frac{P_R}{P_r} = \frac{I^2R}{I^2r} = \frac{R}{r}\)",
    r"\(\frac{P_R}{P_r} = 5\)",
    r"\(P_r = \frac{P_R}{5} = \frac{0.5}{5} = 0.1\) watt"))

at(7)

q(9, "Thermal Properties of Matter",
  p(r"The specific heat of water = 4200 J-kg<sup>&minus;1</sup> K<sup>&minus;1</sup> and the latent heat of ice = \(3.4 \times 10^5\) J-kg<sup>&minus;1</sup>. 100 grams of ice at 0&deg;C is placed in 200 g of water at 25&deg;C. The amount of ice that will melt as the temperature of water reaches 0&deg;C is close to (in grams)"),
  opts("61.7", "69.3", "64.6", "63.8"),
  ["A"],
  p(r"\(MS\Delta T = M\ell\)",
    r"\(\frac{200}{1000} \times 4200 \times 25 = m \times 340 \times 10^3\)",
    r"\(m = 61.7\)"))

q(10, "Kinetic Theory",
  p(r"Match \(C_p/C_v\) ratio for ideal gases with different type of molecules:",
    r"Molecule Type &nbsp;&nbsp;&nbsp;&nbsp; \(C_p / C_v\)",
    r"(A) Monoatomic &nbsp;&nbsp;&nbsp;&nbsp; (I) 7/5",
    r"(B) Diatomic rigid molecules &nbsp;&nbsp;&nbsp;&nbsp; (II) 9/7",
    r"(C) Diatomic non-rigid molecules &nbsp;&nbsp;&nbsp;&nbsp; (III) 4/3",
    r"(D) Triatomic rigid molecules &nbsp;&nbsp;&nbsp;&nbsp; (IV) 5/3"),
  opts(r"(A) &ndash; (III), (B) &ndash; (IV), (C) &ndash; (II), (D) &ndash; (I)",
       r"(A) &ndash; (IV), (B) &ndash; (I), (C) &ndash; (II), (D) &ndash; (III)",
       r"(A) &ndash; (IV), (B) &ndash; (II), (C) &ndash; (I), (D) &ndash; (III)",
       r"(A) &ndash; (II), (B) &ndash; (III), (C) &ndash; (I), (D) &ndash; (IV)"),
  ["B"],
  p(r"\(\gamma = 1 + \frac{2}{f}\)",
    r"For A ; \(f = 3\) ; \(\gamma = 1 + \frac{2}{3} = \frac{5}{3}\)",
    r"For B ; \(f = 5\) ; \(\gamma = 1 + \frac{2}{5} = \frac{7}{5}\)",
    r"For C ; \(f = 7\) ; \(\gamma = 1 + \frac{2}{7} = \frac{9}{7}\)",
    r"For D ; \(f = 6\) ; \(\gamma = 1 + \frac{2}{6} = \frac{4}{3}\)"))

at(8)

q(11, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p(r"Take the breakdown voltage of the zener diode used in the given circuit as 6V. For the input voltage shown in the figure below, the time variation of the output voltage is : (Graphs drawn are schematic and not to the scale)",
    img(11, 8, (385, 240, 835, 365), "the input voltage, a sine wave between +10 V and -10 V about V = 0, and the circuit: a resistor R1 in series with the input, with a zener diode connected across the output Vo")),
  opts(img(11, 8, (240, 372, 590, 510), "output voltage against time: a wave whose positive peaks are flattened at the top and whose negative half-cycles are full sine curves"),
       img(11, 8, (646, 372, 995, 510), "output voltage against time: a wave whose positive half-cycles are full sine curves and whose negative peaks are flattened at the bottom"),
       img(11, 8, (240, 525, 590, 655), "output voltage against time: a wave with both the positive peaks and the negative peaks flattened (clipped at both ends)"),
       img(11, 8, (646, 525, 995, 655), "output voltage against time: an unclipped sine wave with full positive and negative peaks")),
  ["C"],
  p("Based on Theory"))

q(12, "Mechanical Properties of Fluids",
  p(r"A air bubble of radius 1 cm in water has an upward acceleration of 9.8 cms<sup>&minus;2</sup>. The density of water is 1 gm cm<sup>&minus;3</sup> and water offers negligible drag force on the bubble. The mass of the bubble is (g = 980 cm/s<sup>2</sup>)."),
  opts("4.15 gm", "1.52 gm", "4.51 gm", "3.15 gm"),
  ["A"],
  p(r"\(F_b - mg = ma\)",
    r"\(F_b = m(g + a)\)",
    r"\(\frac{4}{3}\pi r^3 \rho g = m(g + a)\)",
    r"\(\frac{4}{3}\pi(1)g = m(980 + 9.8)\)",
    r"\(m = 4.15\)"))

at(9)

q(13, "Motion in a Straight Line",
  p(r"A tennis ball is released from a height h and after freely on a wooden floor it rebounds and reaches height \(h/2\). The velocity versus height of the ball during its motion may be represented graphically by : (graphs are drawn schematically and on not to scale)"),
  opts(img(13, 9, (242, 205, 400, 325), "velocity v against height h graph: a closed loop-like curve through the points h/2 and h on the horizontal axis"),
       img(13, 9, (443, 200, 600, 325), "velocity v against height h graph: curves marked h/2 above and h on the horizontal axis, with the lower curve running down to the left"),
       img(13, 9, (648, 200, 800, 325), "velocity v against height h graph: a straight line from the lower left up to the point h, and a curve marked h/2 above the axis"),
       img(13, 9, (852, 200, 1000, 325), "velocity v against height h graph: a curve from the point h on the horizontal axis falling to negative v at h/2 and then a curved arc above the axis returning to h")),
  ["D"],
  p(r"(i) For uniformly accelerated / deaccelerated motion",
    r"\(v^2 = u^2 \pm 2gh\)",
    r"i.e. v-h graph will be a parabola (because equation is quadratic).",
    r"(ii) Initially velocity is downwards (-ve) and then after collision it reverses its direction with lesser magnitude. i.e. velocity is upwards (+ve). Graph (A) satisfies both these conditions.",
    r"Therefore, correct answer is (A)",
    r"Note that time t = 0 corresponds to the point on the graph where h = d",
    r"Next time collision takes place at 3.",
    img(13, 9, (330, 620, 620, 920), "velocity against height graph with points 1, 2 and 3: at t = 0, h = d (point 1); from 1 to 2 the speed increases downwards; at 2 the collision takes place and the velocity changes direction; from 2 to 3 the speed decreases upwards")),
  note="The working says the answer is graph (A), which is the first graph (option 1 in the question). The printed answer key says (4), the graph whose shape matches the sketch in the working, so the labelling in the solution is inconsistent with the key.")

q(14, "Electrostatic Potential and Capacitance",
  p(r"A two point charges 4q and \(-q\) are fixed on the x-axis at \(x = -d/2\) and \(x = d/2\), respectively. If the third point charge 'q' is taken from the origin to \(x = d\) along the semicircle as shown in the figure, the energy of the charge will :",
    img(14, 9, (535, 1030, 690, 1110), "the x-axis with charge 4q on the left of the origin and charge -q on the right, and a semicircular arc above the axis from the origin to a point to the right of -q")),
  opts(r"Increase by \(\frac{2q^2}{3\pi\epsilon_0 d}\)", r"Increase by \(\frac{2q^2}{4\pi\epsilon_0 d}\)", r"decrease by \(\frac{q^2}{4\pi\epsilon_0 d}\)", r"decrease by \(\frac{4q^2}{3\pi\epsilon_0 d}\)"),
  ["D"],
  p(r"Potential at O,",
    r"\(\Rightarrow V_0 = \frac{K4q}{\frac{d}{2}} + \frac{K(-q)}{\frac{d}{2}} = \frac{6Kq}{d}\)",
    r"Potential at P,",
    r"\(\Rightarrow V_P = \frac{K4q}{\frac{3d}{2}} + \frac{K(-q)}{\frac{d}{2}} = \frac{2Kq}{3d}\)",
    r"Change in potential energy of a charge \(q = q\Delta V = q(V_f - V_i)\)",
    r"\(= q(V_P - V_O)\)",
    r"\(q\left(\frac{2Kq}{3d} - \frac{6Kq}{d}\right) = -\frac{16q^2}{4\pi\varepsilon_0 3d} = -\frac{4q^2}{3\pi\varepsilon_0 d}\)"))

at(10)

q(15, "Moving Charges and Magnetism",
  p(r"A wire A, bent in the shape of an arc of a circle, carrying a current of 2A and having radius 2 cm and another wire B, also bent in the shape of an arc of a circle, carrying a current of 3A and having radius of 4 cm, are placed as shown in the figure. The ratio of the magnetic fields due to the wires A and B at the common centre O is :",
    img(15, 10, (530, 644, 690, 788), "two concentric circular arcs with common centre O: the inner arc A of radius 2 cm and the outer arc B of radius 4 cm, with the angles 60 degrees and 90 degrees marked at O and the current directions shown by arrows")),
  opts("6 : 5", "6 : 4", "2 : 5", "4 : 6"),
  ["A"],
  p(r"\(B_C = \frac{\mu_0 I}{4\pi R}(\theta)\) \(\quad(\theta\) angle substance at centre)",
    r"\(\frac{B_{\text{large}}}{B_{\text{small}}} = \frac{i_1}{i_2} \times \frac{R_2}{R_1}\,\frac{(2\pi - \pi/2)}{(2\pi - \pi/3)}\)",
    r"\(= \frac{2}{2} \times \frac{2}{3} \times \frac{3\pi}{2} \times \frac{3}{5\pi} = \frac{6}{5}\)"),
  note="The printed working has a muddled arithmetic line (the factors as written do not multiply to 6/5) and its labels large/small and i1, i2 are not matched to wires A and B. The answer 6 : 5 is as printed.")

at(11)

q(16, "Dual Nature of Radiation and Matter",
  p(r"Given figure shows few data points in a photo-electric effect experiment for a certain metal. The minimum energy for ejection of electrons from its surface is : (Planck's constant \(h = 6.62 \times 10^{-34}\) J-s)",
    img(16, 11, (535, 210, 690, 365), "graph of stopping potential V_stop (V) against frequency f (10^14 Hz): a straight line through the points B (5.5, 0) and C (6, V), with the axis marked at 5")),
  opts("2.10 eV", "2.59 eV", "1.93 eV", "2.27 eV"),
  ["D"],
  p(img(16, 11, (230, 465, 555, 675), "stopping potential V_s against frequency in 10^14 Hz: a straight line cutting the frequency axis at 5.5 and passing through the point at 6 on the potential axis and frequency v, with the line extended dashed to the left"),
    r"Threshold Energy \(= h\nu\)",
    r"\(= 6.62 \times 10^{-34} \times 5.5 \times 10^{14}\) J",
    r"Work function \(= \frac{6.62 \times 5.5 \times 10^{-20}}{1.6 \times 10^{-19}}\) eV \(= 2.27\) eV"))

q(17, "Waves",
  p(r"For a transverse wave travelling along a straight line, the distance between two peaks (crests) is 5m, while the distance between one crest and one trough is 1.5 m. The possible wavelengths (in m) of the waves are :"),
  opts(r"1, 3, 5", r"\(\frac{1}{2}, \frac{1}{4}, \frac{1}{6}, \ldots\ldots\)", r"\(\frac{1}{1}, \frac{1}{3}, \frac{1}{5}, \ldots\ldots\)", r"1, 2, 3, \(\ldots\ldots\)"),
  ["C"],
  p(r"Trough to crest distance",
    r"\(1.5 = (2n_1 + 1)\frac{\lambda}{2}\) \(\quad\ldots(1)\)",
    r"Trough to trough distance",
    r"\(5 = (n_2\lambda)\) \(\quad\ldots(2)\)",
    r"from (1) and (2)",
    r"\(\frac{1.5}{5} = \frac{2n_1 + 1}{2(n_2)}\)",
    r"\(3n_2 = 10n_1 + 5\)",
    r"\(n_1\) and \(n_2\) are integer",
    r"(1) \(n_1 = 1,\ n_2 = 5,\ \lambda = 1\)",
    r"(2) \(n_1 = 4,\ n_2 = 15,\ \lambda = 1/3\)",
    r"(3) \(n_1 = 7,\ n_2 = 25,\ \lambda = 1/5\)"))

at(12)

q(18, "Motion in a Plane",
  p(r"Starting from the origin at time t = 0, with initial velocity \(5\hat{j}\ \mathrm{ms^{-1}}\), a particle moves in the x-y plane with a constant acceleration of \((10\hat{i} + 4\hat{j})\ \mathrm{ms^{-2}}\). At time t, its coordinates are (20m, \(y_0\) m). The values of t and \(y_0\) are, respectively :"),
  opts("4s and 52 m", "2s and 24 m", "2s and 18 m", "5s and 25 m"),
  ["C"],
  p(r"Equation (1)",
    r"\(S_x = \frac{1}{2}a_x t^2\)",
    r"\(20 = \frac{1}{2} \times 10 \times t^2\)",
    r"\(t = 2\)",
    r"Equation (2)",
    r"\(S_y = u_y t + \frac{1}{2}a_y t^2\)",
    r"\(y = 5(2) + \frac{1}{2}(4)(2)^2\)",
    r"\(y = 18\)"))

q(19, "Units and Measurement",
  p(r"Dimensional formula for thermal conductivity is (here K denotes the temperature) :"),
  opts(r"\(\mathrm{MLT^{-2}K}\)", r"\(\mathrm{MLT^{-3}K^{-1}}\)", r"\(\mathrm{MLT^{-3}K}\)", r"\(\mathrm{MLT^{-2}K^{-2}}\)"),
  ["B"],
  p(r"\(k = \frac{(Q/t)\Delta x}{A\Delta T}\)",
    r"\(= \frac{M^1L^2T^{-2}(L)}{L^2K(T)} = M^1L^1T^{-3}K^{-1}\)"))

at(13)

q(20, "Electromagnetic Induction",
  p(r"A small bar magnet is moves through a coil at constant speed from one end to the other. Which of the following series of observations will be seen on the galvanometer G attached across the coil ?",
    img(20, 13, (460, 205, 775, 295), "a coil with a galvanometer G connected across it; a bar magnet moves through the coil, with three positions marked: a (entry at the right), b (completely inside) and c (exit at the left)"),
    r"Three positions shown describe : (a) the magnet's entry (b) magnet is completely inside and (c) magnet's exit."),
  opts(img(20, 13, (240, 375, 475, 465), "three galvanometer dials for (a), (b), (c): the needle points straight up in (a) and (b) and is deflected to the right in (c)"),
       img(20, 13, (580, 372, 810, 462), "three galvanometer dials for (a), (b), (c): the needle points straight up in all three"),
       img(20, 13, (240, 478, 468, 565), "three galvanometer dials for (a), (b), (c): the needle is deflected to the right in (a), points straight up in (b) and is deflected to the left in (c)"),
       img(20, 13, (578, 475, 805, 565), "three galvanometer dials for (a), (b), (c): the needle is deflected to the right in (a), points straight down in (b) and is deflected to the lower left in (c)")),
  ["C"],
  p("Theory Based"))

q(21, "System of Particles and Rotational Motion",
  p(r"ABC is a plane lamina of the shape of an equilateral triangle. D, E are mid-points of AB, AC and G is the centroid of the lamina. Moment of inertia of the lamina about an axis passing through G and perpendicular to the plane ABC is \(I_0\). If part ADE is removed, the moment of inertia of the remaining part about the same axis is \(\frac{NI_0}{16}\) where N is an integer. Value of N is :",
    img(21, 13, (555, 990, 670, 1100), "an equilateral triangle ABC with D and E the mid-points of AB and AC, the line DE drawn, and the centroid G marked inside")),
  [],
  {"value": 11, "tolerance": 0},
  p(r"Let mass of lamina = m, and length of side = \(\ell\), then moment of inertia of lamina about an axis passing through G and perpendicular to the plane.",
    r"\(I_0 \propto m\ell^2\)",
    r"\(I_0 = km\ell^2\)",
    img(21, 14, (215, 495, 480, 738), "the triangle ABC divided into four equal small triangles by joining the mid-points D, E, F of its sides, each of mass m/4 and side l/2, with the centroid G in the middle triangle DEF"),
    r"Let moment of inertia of DEF \(= I_1\) about G",
    r"then, \(I_1 \propto \left(\frac{m}{4}\right)\left(\frac{\ell}{2}\right)^2 \propto \frac{m\ell^2}{16}\)",
    r"\(I_1 = \frac{I_0}{16}\)",
    r"Let \(I_{ADE} = I_{BDF} = I_{EFC} = I_2\)",
    r"then, \(3I_2 + I_1 = I_0\)",
    r"\(3I_2 + \frac{I_0}{16} = I_0 \Rightarrow I_2 = \frac{5I_0}{16}\)",
    r"So, Moment of inertia of DECB \(= 2I_2 + I_1 = 2\left(\frac{5I_0}{16}\right) + \left(\frac{I_0}{16}\right) = \frac{11I_0}{16}\)"))

at(14)

q(22, "Ray Optics and Optical Instruments",
  p(r"In a compound microscope, the magnified virtual image is formed at a distance of 25 cm from the eye-piece. The focal length of its objective lens is 1cm. If the magnification is 100 and the tube length of the microscope is 20 cm, then the focal length of the eye-piece lens (in cm) is ________"),
  [],
  {"value": 5, "tolerance": 0},
  p(r"\(M = \frac{v_0}{u_0}\left(1 + \frac{D}{f_e}\right)\)",
    r"\(M = \frac{L}{f_0}\left(1 + \frac{D}{f_e}\right)\)",
    r"\(100 = \frac{20}{(1)}\left(1 + \frac{25}{f_e}\right)\) ; \(5 = 1 + \frac{25}{f_e}\)",
    r"\(4 = \frac{25}{f_e}\) ; \(f_e = \frac{25}{4} = 6.25\) cm"),
  status="NEEDS_REVIEW",
  key="NTA answer as quoted by Resonance (Resonance's own answer: 6.25)",
  note="Checked on review: the answer depends on the approximation used, so it cannot be settled from the paper. M = (L/f0)(1 + D/fe) with the image at 25 cm gives 6.25 (Resonance); M = (L/f0)(D/fe) (normal-adjustment formula) gives 5 (NTA); exact lens equations with tube length 20 cm = v0 + ue give fe = 475/106 = 4.48. Human: check the final NTA key for 4 Sep 2020 Shift 1 Q22 (whether 6.25 was also accepted) and set the value or a range to match.")

at(15)

q(23, "System of Particles and Rotational Motion",
  p(r"A circular disc of mass M and radius R is rotating about its axis with angular speed \(\omega_1\). If another stationary disc having radius \(\frac{R}{2}\) and same mass M is dropped co-axially on to the rotating disc. Gradually both discs attain constant angular speed \(\omega_2\). The energy lost in the process is p% of the initial energy. Value of p is ___________"),
  [],
  {"value": 20, "tolerance": 0},
  p(img(23, 15, (210, 690, 645, 810), "three pictures of discs on a common vertical axis: a disc of moment of inertia I1 rotating with angular speed omega 1, a stationary disc of moment of inertia I2 with omega 2, and the two discs together rotating with angular speed omega"),
    r"Angular momentum conservation",
    r"\(I_1\omega_1 + I_2\omega_2 = (I_1 + I_2) \times \omega_f\)",
    r"\(\frac{MR^2}{2} \times \omega + 0 = \left(\frac{MR^2}{2} + \frac{MR^2}{8}\right)\omega_f\)",
    r"\(\omega_f = \frac{4}{5}\omega\)",
    r"Final K.E., \(K_f = \frac{1}{2}\left(\frac{MR^2}{2} + \frac{MR^2}{8}\right)\frac{16}{25}\omega^2\)",
    r"\(K_f = \frac{MR^2\omega^2}{5}\) ; \(K_i = \frac{1}{2}\left(\frac{MR^2}{2}\right)\omega^2 = \frac{MR^2\omega^2}{4}\)",
    r"Percentage loss in kinetic energy \(\%\ \text{loss} = \frac{\frac{MR^2\omega^2}{4} - \frac{MR^2\omega^2}{5}}{\frac{MR^2\omega^2}{4}} \times 100 = 20\%\)"))

at(16)

q(24, "Kinetic Theory",
  p(r"A closed vessel contains 0.1 mole of a monoatomic ideal gas at 200 K. If 0.05 mole of the same gas at 400 K is added to it, the final equilibrium temperature (in K) of the gas in the vessel will be close to_______"),
  [],
  {"value": 266.67, "tolerance": 0.67},
  p(r"\((0.1)(200) + (0.05)(400) = (0.15)T\)",
    r"\(T = \frac{20 + 20}{0.15} = \frac{800}{3} = 266.67\)"),
  key="Verified on review (NTA key: 266, Resonance: 266.67 ≈ 267)",
  note="Energy conservation gives T = (0.1 x 200 + 0.05 x 400)/0.15 = 800/3 = 266.67 K. The two keys differ only in rounding, so the value is 266.67 with tolerance 0.67, accepting 266 and 267.")

q(25, "Atoms",
  p(r"In the line spectra of hydrogen atom, difference between the largest and the shortest wavelengths of the Lyman series is 304 &Aring;. The corresponding difference for the Paschan series in &Aring; is :________"),
  [],
  {"value": 10553.14, "tolerance": 0.5},
  p(r"Lyman ; \(\frac{1}{\lambda_{\min}} = R(1) = R\) ; \(n = \infty\) to 1",
    r"\(\frac{1}{\lambda_{\max}} = R\left\{1 - \frac{1}{4}\right\} = \frac{3R}{4}\) ; \(n = 2\) to 1",
    r"\(\Rightarrow \lambda_{\max} - \lambda_{\min} = \frac{4}{3R} - \frac{1}{R}\)",
    r"\(304 = \frac{1}{3R}\) \(\quad\ldots\)(a)",
    r"Paschen : \(\frac{1}{\lambda'_{\min}} = R\left(\frac{1}{9}\right)\) and \(\frac{1}{\lambda'_{\max}} = R\left(\frac{1}{9} - \frac{1}{16}\right) = \frac{7R}{16 \times 9}\)",
    r"\(\lambda'_{\max} - \lambda'_{\min} = \frac{16 \times 9}{7R} - \frac{9}{R} = \frac{81}{7R}\) \(\quad\ldots\)(b)",
    r"\(\frac{(b)}{(a)} = \frac{x}{3 \times 304} = \frac{81}{7}\) \(\Rightarrow\) \(x = 10553.14\)"),
  key="Verified on review (NTA key: 10553, Resonance: 10553.14)",
  note="The question printed 305 Å, but the working and both keys use 304 Å (10553 follows only from 304), so the text is restored to 304 Å. Lyman difference = 1/(3R) = 304 Å and Paschen difference = 81/(7R), giving 304 x 243/7 = 10553.14 Å; tolerance 0.5 accepts 10553.")

paper.save()
