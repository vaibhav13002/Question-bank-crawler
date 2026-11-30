"""1 Sep 2021 Shift 2, Physics (Q1-Q30), from Resonance's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2021-09-01-s2-phy")
q, img, at = paper.q, paper.img, paper.at

NUM_NOTE = "The PDF numbers the numerical-value questions 1 to 10 again after the single-choice questions 1 to 20; they are numbered 21 to 30 here."

at(2)

q(1, "Gravitation",
  p("Four particle of mass M, move along a circle of radius R under the action of their mutual gravitational attraction as shown in figure. The speed of each particle is :",
    img(1, 2, (500, 440, 690, 635), "a circle of radius R with four equal masses M on it at the ends of two perpendicular diameters; the four radii of length R meet at the centre at 90 degrees")),
  opts(r"\(\frac{1}{2}\sqrt{\frac{GM}{R(2\sqrt{2}+1)}}\)",
       r"\(\frac{1}{2}\sqrt{\frac{GM}{R}}(2\sqrt{2}-1)\)",
       r"\(\frac{1}{2}\sqrt{\frac{GM}{R}}(2\sqrt{2}+1)\)",
       r"\(\sqrt{\frac{GM}{R}}\)"),
  ["C"],
  p(img(1, 2, (170, 795, 365, 990), "a circle with a mass M at the top, bottom, left and right; the horizontal and vertical radii R are dashed, the top mass is joined by dashed lines to the left and right masses, and the angle between the vertical and the line to the left mass is 45 degrees"),
    r"\(F_{net} = F_1 + 2F_2\cos 45^\circ\)",
    r"\(= \frac{GM^2}{(2R)^2} + 2\times\frac{GM^2}{(\sqrt{2}R)^2}\times\frac{1}{\sqrt{2}} = \frac{GM^2}{4R^2} + \frac{GM^2}{\sqrt{2}R^2} = \frac{(4+\sqrt{2})GM^2}{4\sqrt{2}R^2}\)",
    r"Now \(F_C = F_{net}\)",
    r"\(\frac{MV^2}{R} = \frac{(4+\sqrt{2})GM^2}{4\sqrt{2}R^2}\)",
    r"\(V = \sqrt{\frac{(4+\sqrt{2})}{4\sqrt{2}}\frac{GM}{R}}\)"),
  note="In options (2) and (3) the square root covers only GM/R, as printed; the working gives \\(\\frac{1}{2}\\sqrt{(2\\sqrt{2}+1)\\frac{GM}{R}}\\), and the answer key is (3).")

at(3)

q(2, "Thermal Properties of Matter",
  p(r"Due to cold weather a 1 m water pipe of cross-sectional area 1cm<sup>2</sup> is filled with ice at &minus;10&deg;C. Resistance heating is used to melt the ice. Current of 0.5 A is passed through 4 k\(\Omega\) resistance. Assuming that all the heat produced is used for melting, what is the minimum time required ?",
    r"(Given latent heat of fusion for water/ ice = \(3.33\times 10^5\) J kg<sup>&minus;1</sup>, specific heat of ice = \(2\times 10^3\) J kg<sup>&minus;1</sup> and density of ice = \(10^3\) kg /m<sup>3</sup>)"),
  opts("0.353 s", "3.53 s", "70.6 s", "35.3 s"),
  ["D"],
  p(r"\(i^2Rt = mS\Delta T + mL\)",
    r"\(\Rightarrow (1)^2\times 10^3\times t = (10^3\times 1\times 10^{-4})\times 2400\times 10 + (10^3\times 1\times 10^{-4})\times 330\times 10^3\)",
    r"\(\Rightarrow t = 24\times 10^3\times 10^{-4} + 33\times 10^4\times 10^{-4}\)",
    r"\(T = 2.4 + 33\)",
    r"\(T = 35.4\) sec"),
  note="The working uses 2400 for the specific heat and 4 k\\(\\Omega\\) as 10<sup>3</sup> \\(\\Omega\\), and ends at 35.4 s, slightly different from the data in the question; the answer key is (4) 35.3 s.")

q(3, "Electric Charges and Fields",
  p(r"A cube is placed inside an electric field, \(\vec{E} = 150y^2\hat{j}\). The side of the cube is 0.5m and is placed in the field as shown in the given figure. The charge inside the cube is:",
    img(3, 3, (420, 725, 770, 905), "a cube drawn with its top and bottom faces hatched, placed on axes with y up, x to the right and z towards the viewer; the lower face is on the x-z plane")),
  opts(r"\(8.3\times 10^{-12}\) C", r"\(8.3\times 10^{-11}\) C", r"\(3.8\times 10^{-12}\) C", r"\(3.8\times 10^{-11}\) C"),
  ["B"],
  p(img(3, 3, (170, 990, 420, 1175), "the cube with its base on the x-z plane, y axis upward through the face with an upward arrow, E = 0 marked at the bottom face, and side 0.5 m marked"),
    r"By Gauss law \(\oint \vec{E}\cdot d\vec{s} = \frac{q_{in}}{\varepsilon_0}\)",
    r"\(\varepsilon_0(150)(0.5)^2\times (0.5)^2 = q_{in}\)",
    r"\(q_{in} = \frac{8.85\times 10^{-12}\times 150}{16} = 8.3\times 10^{-11}\) C"))

at(4)

q(4, "Nuclei",
  p("The half life period of a radioactive element x is same as the mean life time of another radioactive element y. Initially they have the same number of atoms. Then:"),
  opts(r"x and y have same decay rate initially and later on different decay rate .",
       "x and y decay at the same rate always",
       "x &ndash; will decay faster than y.",
       "y &ndash; will decay faster than x."),
  ["D"],
  p(r"\(\frac{0.693}{\lambda_x} = \frac{1}{\lambda_y}\)",
    r"\(\lambda_x = 0.693\lambda_y\) ; \(\lambda_x \lt \lambda_y\)"))

q(5, "Units and Measurement",
  p(r"A student determined Young's Modulus of elasticity using the formula \(Y = \frac{MgL^3}{4bd^3\delta}\). The value of g is taken to be 9.8 m/s<sup>2</sup>, without any significant error, his observation are as following.",
    "<table><thead><tr><th>Physical Quantity</th><th>Least count of the Equipment Used for measurement</th><th>Observed Value</th></tr></thead>"
    "<tbody><tr><td>Mass (M)</td><td>1 g</td><td>2kg</td></tr>"
    "<tr><td>Length of bar (L)</td><td>1 mm</td><td>1m</td></tr>"
    "<tr><td>Breadth of bar (b)</td><td>0.1mm</td><td>4 cm</td></tr>"
    "<tr><td>Thickness of bar (d)</td><td>0.01 mm</td><td>0.4 cm</td></tr>"
    "<tr><td>Depression (\\(\\delta\\))</td><td>0.01 mm</td><td>5 mm</td></tr></tbody></table>",
    "Then the fractional error in the measurement of Y is :"),
  opts("0.083", "0.0155", "0.155", "0.0083"),
  ["B"],
  p(r"\(Y = \frac{MgL^3}{4bd^3\delta}\)",
    r"\(\frac{dy}{y} = \frac{dm}{m} + 3\frac{dl}{l} + \frac{db}{b} + 3\frac{dd}{d} + \frac{d\delta}{\delta} = 0.005 + 3\times 0.01 + 0.025 + 3\times 0.0025 + 0.002 = 0.0155\ \%\)"),
  note="The first three terms of the printed working (0.005, 0.01, 0.025) do not match the data; the terms that follow from the data (0.0005, 0.001, 0.0025) do add up to 0.0155, the answer key.")

at(5)

q(6, "Work, Energy and Power",
  p(r"A body of mass 'm' dropped from a height 'h' reaches the ground with a speed of \(0.8\sqrt{gh}\). The value of work done by the air &ndash; friction is :"),
  opts("&minus; 0.68 mgh", "0.64 mgh", "mgh", "1.64 mgh"),
  ["A"],
  p("Using Work energy theorem :",
    r"\(W_f + W_g = \frac{1}{2}mv^2 - 0\)",
    r"\(W_f = -mgh + \frac{1}{2}m(0.8)^2gh\)",
    r"\(= -mgh + 0.32\ mgh\)",
    r"\(= -mgh(0.68) = -6.8mh\)"),
  note="The last line of the working is printed as \\(-6.8mh\\); it should be \\(-0.68\\ mgh\\), which is option (1).")

q(7, "Electromagnetic Waves",
  p(r"Electric field of a plane electromagnetic wave propagating through a non magnetic medium is given by \(E = 20\cos(2\times 10^{10}t - 200x)\) V/m. The dielectric constant of the medium is equal to : (Take \(\mu_r = 1\))"),
  opts("3", r"\(\frac{1}{2}\)", "2", "9"),
  ["D"],
  p(r"\(v = \frac{\omega}{x} = \frac{20\times 10^{10}}{20\times 10^2} = 10^8\) m/s",
    r"\(n = \frac{C}{v} = \frac{3\times 10^8}{10^8} = 3 = \sqrt{\mu_r\varepsilon_r}\)  (\(\mu_r = 1\) given)",
    r"\(\varepsilon_r = 9\)"))

q(8, "Electrostatic Potential and Capacitance",
  p(r"A capacitor is connected to a 20 V battery through a resistance of 10\(\Omega\). it is found that the potential difference across the capacitor rises to 2 V in 1 \(\mu\)s. The capacitance of the capacitor is ………\(\mu\)F.",
    r"Given \(\ln\left(\frac{10}{9}\right) = 0.105\)"),
  opts("1.85", "9.52", "0.95", "0.105"),
  ["C"],
  p(r"\(V = V_0\left(1 - e^{-t/RC}\right)\)",
    r"\(2 = 20\left(1 - e^{-\frac{1\mu s}{10C}}\right)\)",
    r"\(\frac{1}{10} = 1 - e^{-\frac{1\times 10^{-6}}{10C}}\)",
    r"\(e^{-\frac{1\times 10^{-6}}{10C}} = \frac{9}{10}\)",
    r"\(\frac{1\times 10^{-6}}{10C} = \ln\frac{10}{9}\)",
    r"\(C = \frac{1\times 10^{-6}}{10\times\ln\frac{10}{9}} = \frac{10^{-7}}{1.05} = \frac{1}{1.05}\ \mu F = \frac{100}{105}\ \mu F = 0.95\ \mu F\)"),
  note="The working's step \\(e^{-x} = \\frac{9}{10}\\) is followed by \\(x = \\ln\\frac{9}{10}\\), as printed, with the sign dropped; it should be \\(\\ln\\frac{10}{9}\\) (the value 0.105 used afterwards is that of \\(\\ln\\frac{10}{9}\\)).")

at(6)

q(9, "Work, Energy and Power",
  p("An object of mass 'm' is being moved with a constant velocity under the action of an applied force of 2N along a frictionless surface with following surface profile. The correct applied force vs distance graph will be :",
    img(9, 6, (460, 735, 730, 895), "a block of mass m on the left slope of a triangular profile that rises at angle theta from the left end to a peak and falls at angle theta to the right end; the total base length is D and the applied force acts up the slope")),
  opts(img(9, 6, (200, 950, 385, 1135), "force F against distance x: F is -2N for the first part of the distance D, then +2N for the second part, as two rectangles of equal width, the first below and the second above the axis"),
       img(9, 6, (635, 970, 810, 1135), "force F against distance x: a triangle above the axis rising linearly from zero to 2N at the middle of D and falling back to zero at D"),
       img(9, 6, (205, 1160, 385, 1335), "force F against distance x: a triangle below the axis falling from zero to -2N at the middle of D and returning to zero at D"),
       img(9, 6, (635, 1140, 810, 1335), "force F against distance x: F is +2N for the first part of the distance D, then -2N for the second part, as two rectangles of equal width, the first above and the second below the axis")),
  ["D"],
  None)

at(7)

q(10, "Oscillations",
  p("A mass of 5kg is connected to a spring. The potential energy curve of the simple harmonic motion executed by the system is shown in the figure. A simple pendulum of length 4 m has the same period of oscillation as the spring system. What is the value of acceleration due to gravity on the planet where these experiments are performed?",
    img(10, 7, (472, 380, 720, 588), "graph of potential energy U in joules against x in metres: a parabola with its minimum of 0 at x = 2 m, rising to 10 J at x = 0 and at x = 4 m")),
  opts(r"10 m / s<sup>2</sup>", r"5 m / s<sup>2</sup>", r"9.8 m / s<sup>2</sup>", r"4 m/ s<sup>2</sup>"),
  ["D"],
  p(r"From the figure, \(A = 2\) m",
    r"\(\frac{1}{2}m\omega^2A^2 = 10\)",
    r"\(\frac{1}{2}m\omega^2(2)^2 = 10\)",
    r"\(m\omega^2 = 5\)",
    r"\(5(\omega^2) = 5\)",
    r"\(\omega^2 = 1\)",
    r"\(\omega = 1\)",
    r"\(T = \frac{2\pi}{\omega} = 2\pi\)",
    r"\(2\pi\sqrt{\frac{\ell}{g_p}} = 2\pi\)",
    r"\(2\pi\sqrt{\frac{4}{g_p}} = 2\pi\)",
    r"\(g_p = 4\) m/s<sup>2</sup>"))

at(8)

q(11, "Magnetism and Matter",
  p("Following plots show Magnetization (M) vs Magnetising field (H) and Magnetic susceptibility (x) vs Temperature (T) graph:",
    img(11, 8, (170, 226, 820, 580), "four graphs. (a) M against H: a straight line through the origin with negative slope. (b) M against H: a straight line through the origin with positive slope. (c) susceptibility against T: a horizontal line below the T axis, at a constant negative value. (d) susceptibility against T: a curve above the T axis falling steeply and flattening as T increases"),
    "Which of the following combination will be represented by a diamagnetic material ?"),
  opts("(b) , (d)", "(b) , (c)", "(a) , (d)", "(a) , (c)"),
  ["D"],
  None)

q(12, "Dual Nature of Radiation and Matter",
  p("The temperature of an ideal gas in 3 &ndash; dimensions is 300 K. The corresponding de Broglie wavelength of the electron approximately at 300 K, is:",
    r"[m<sub>e</sub> = mass of electron = \(9\times 10^{-31}\) kg",
    r"h = Planck constant = \(6.6\times 10^{-34}\) J s",
    r"k<sub>B</sub> = Boltzmann constant = \(1.38\times 10^{-23}\) JK<sup>&minus;1</sup> ]"),
  opts("6.26 nm", "3.25 nm", "8.46nm", "2.26 nm"),
  ["A"],
  p(r"\(k = 1.38\times 10^{-23}\) J/K",
    r"Mass of electron \(= 9\times 10^{-31}\) kg",
    r"\(\lambda_D = \frac{h}{\sqrt{2m\frac{3}{2}kT}} = \frac{h}{\sqrt{3mkT}}\)",
    r"\(= \frac{6.6\times 10^{-34}}{\sqrt{3\times 9\times 10^{-31}\times 1.38\times 10^{-23}\times 300}} = \frac{6.6\times 10^{-34}}{105.72\times 10^{-27}} = 62\) &Aring;",
    r"Thus \(x = 62\) &Aring;"))

at(9)

q(13, "Electromagnetic Induction",
  p("For the given circuit the current i through the battery when the key in closed and the steady state has been reached is ……..",
    img(13, 9, (450, 225, 740, 435), "a 30 V battery in series with a 2 ohm resistor and a key (switch) at the bottom, feeding three parallel branches: an inductor of 0.5 mH in series with a 3 ohm resistor, an inductor of 0.2 H in series with a 3 ohm resistor, and a single 3 ohm resistor; the current i leaves the battery")),
  opts("0 A", "25 A", "10 A", "6 A"),
  ["C"],
  p(r"\(I = \frac{30}{3} = 10\) A"))

q(14, "Units and Measurement",
  p(r"Two resistors \(R_1 = (4\pm 0.8)\ \Omega\) and \(R_2 = (4\pm 0.4)\ \Omega\) are connected in parallel. The equivalent resistance of their parallel combination will be:"),
  opts(r"\((4\pm 0.3)\ \Omega\)", r"\((2\pm 0.4)\ \Omega\)", r"\((4\pm 0.4)\ \Omega\)", r"\((2\pm 0.3)\ \Omega\)"),
  ["D"],
  p(img(14, 9, (170, 880, 475, 1050), "two resistors in parallel between points A and B, labelled 4 plus or minus 0.8 (upper) and 4 plus or minus 0.4 (lower)"),
    r"\(\frac{\Delta R}{R^2} = \frac{\Delta R_1}{R_1^2} + \frac{\Delta R_2}{R_2^2}\)",
    r"\(\Delta R = (R)^2\left[\frac{\Delta R_1}{R_1^2} + \frac{\Delta R_2}{R_2^2}\right]\)",
    r"\(= (2)^2\left[\frac{0.8}{4^2} + \frac{0.4}{4^2}\right]\)",
    r"\(= [0.2 + 0.1] = 0.3\)",
    r"\(R_{net} = R + \Delta R = 2\pm 0.3\)"),
  key="Verified on review (printed key: option 4)",
  note="The source prints R1 = (4 ± 0.4) Ω, but its figure and working use R1 = (4 ± 0.8) Ω; with 0.4 for both the error would be 0.2 and no option fits. R1 is restored here to (4 ± 0.8) Ω, which gives ΔR = 2^2 (0.8/16 + 0.4/16) = 0.3, so R = (2 ± 0.3) Ω, option 4.")

at(10)

q(15, "Moving Charges and Magnetism",
  p("There are two infinitely long straight current carrying conductors and they are held at right angles to each other so that their common ends meet at the origin as shown in the figure given below. The ratio of current in both conductors is 1: 1. The magnetic field at point P is ……..",
    img(15, 10, (470, 270, 735, 497), "axes x and y with origin O; one conductor along the y axis carrying current I upward from the origin to infinity, the other along the x axis carrying current I towards the origin from infinity; the point P(x, y) is joined to O by a dashed line, with angles theta 1 and theta 2 marked at P between the dashed line and the perpendiculars to the two conductors")),
  opts(r"\(\frac{\mu_0 I}{4\pi xy}\left[\sqrt{x^2+y^2} - (x+y)\right]\)",
       r"\(\frac{\mu_0 Ixy}{4\pi}\left[\sqrt{x^2+y^2} - (x+y)\right]\)",
       r"\(\frac{\mu_0 I\,xy}{4\pi}\left[\sqrt{x^2+y^2} + (x+y)\right]\)",
       r"\(\frac{\mu_0 I}{4\pi xy}\left[\sqrt{x^2+y^2} + (x+y)\right]\)"),
  ["D"],
  p(r"\(B = \frac{\mu_0 I}{4\pi y}(1+\sin\theta_1) + \frac{\mu_0 I}{4\pi x}(1+\sin\theta_2)\)",
    r"\(B = \frac{\mu_0 I}{4\pi y}\left(1+\frac{x}{\sqrt{x^2+y^2}}\right) + \frac{\mu_0 I}{4\pi x}\left(1+\frac{y}{\sqrt{x^2+y^2}}\right)\)",
    r"\(B = \frac{\mu_0 I}{4\pi x} + \frac{\mu_0 I}{4\pi y} + \frac{\mu_0 I}{4\pi}\left[\frac{x}{y\sqrt{x^2+y^2}} + \frac{y}{x\sqrt{x^2+y^2}}\right] = \frac{\mu_0 I}{4\pi}\left[\frac{1}{x}+\frac{1}{y}\right] + \frac{\mu_0 I}{4\pi}\frac{\sqrt{x^2+y^2}}{xy} = \frac{\mu_0 I}{4\pi}\left[\frac{x+y+\sqrt{x^2+y^2}}{xy}\right]\)"))

q(16, "Electromagnetic Induction",
  p(r"A square loop of side 20 cm and resistance 1\(\Omega\) is moved towards right a constant speed \(v_0\). The right arm of the loop is in a uniform magnetic field of 5 T. The field is perpendicular to the plane of the plane of loop and is going into it. The loop is connected to a network of resistor each of value 4 \(\Omega\). What should be the value of \(v_0\) so that a steady current of 2 mA flows in the loop?",
    img(16, 10, (320, 1106, 745, 1290), "a square loop at the right, with its right-hand part inside a region of crosses (field into the page), moving right with speed v0; its left side is joined by two wires to a network at the left of four 4 ohm resistors, two in the upper row either side of a point P and two in the lower row either side of a point Q")),
  opts("1 cm/s", r"\(10^{-2}\) cm/s", r"\(10^2\) m/s", "1 m/s"),
  ["A"],
  p(r"The loop is joined to P and Q; between P and Q the network is two paths of \(4 + 4 = 8\ \Omega\) in parallel, i.e. \(4\ \Omega\). So \(R_{eq} = 1 + 4 = 5\ \Omega\).",
    r"\(\frac{B\ell v_0}{R_{eq}} = 2\ \mathrm{mA}\)",
    r"\(v_0 = \frac{2\ \mathrm{mA}\times R_{eq}}{B\ell}\)",
    r"\(= \frac{2\times 10^{-3}\times 5}{5\times(0.2)} = 10^{-2}\) m/s = 1 cm/s"),
  key="Verified on review (printed key: 1, i.e. option 1)",
  note="The printed key is '1', i.e. option (1) 1 cm/s, but the printed working uses 200 mA instead of the question's 2 mA and reaches 1 m/s. With 2 mA and R_eq = 1 + (8 || 8) = 5 Ω, v0 = 2 x 10^-3 x 5/(5 x 0.2) = 1 cm/s, option (1); the solution has been corrected.")

at(11)

q(17, "Ray Optics and Optical Instruments",
  p(r"A glass tumbler having inner depth of 17.5 cm is kept on a table. A student starts pouring water (\(\mu = 4/3\)) into it while looking at the surface of water from the above. When he feels that the tumbler is half filled, he stops pouring water. Up to what height, the tumbler is actually filled?"),
  opts("7.5 cm", "10 cm", "8.75 cm", "11.7 cm"),
  ["B"],
  p(r"Height of water observed by observer \(= \frac{H}{\mu_w} = \frac{H}{(4/3)} = \frac{3H}{4}\)",
    r"Height of air observed by observer \(= 17.5 - H\)",
    "According to question, both height observed by observer is same.",
    r"\(\frac{3H}{4} = 17.5 - H\)",
    r"\(\Rightarrow H = 10\) cm"))

q(18, "Motion in a Plane",
  p(r"The ranges and heights for two projectiles projected with the same initial velocity at angles 42&deg; and 48&deg; with the horizontal are \(R_1, R_2\) and \(H_1, H_2\) respectively. Choose the correct option."),
  opts(r"\(R_1 \gt R_2\) and \(H_1 = H_2\)", r"\(R_1 = R_2\) and \(H_1 \lt H_2\)",
       r"\(R_1 \lt R_2\) and \(H_1 \lt H_2\)", r"\(R_1 = R_2\) and \(H_1 = H_2\)"),
  ["B"],
  p(r"\(42^\circ + 48^\circ = 90^\circ\)",
    r"Then range will be same \(R_1 = R_2\)",
    r"\(\theta_1 \lt \theta_2\)",
    r"So \(H_1 \lt H_2\)"))

at(12)

q(19, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p(r"In the given figure, each diode has a forward bias resistance of 30 \(\Omega\) and infinite resistance in revers bias. The current \(I_1\) will be :",
    img(19, 12, (460, 230, 640, 480), "a 200 V battery in series with a 20 ohm resistor feeding three parallel branches, each a diode in series with a 130 ohm resistor; the upper two diodes point to the right and the lowest points to the left (reverse biased); the current I1 leaves the battery")),
  opts("2A", "3.75 A", "2.73 A", "2.35 A"),
  ["A"],
  p(img(19, 12, (170, 590, 380, 820), "the same circuit redrawn: a 200 V battery and 20 ohm resistor in series with three parallel branches of a diode and 130 ohm resistor, the lowest diode reversed"),
    r"\(R_{eq} = \frac{160}{2} + 20\)",
    r"\(R_{eq} = 80 + 20 \Rightarrow R_{eq} = 100 \Rightarrow i = \frac{200}{100} = 2\) A"))

q(20, "Laws of Motion",
  p(r"A block of mass m slides on the wooden wedge, which in turn slides backwards on the horizontal surface. The acceleration of the block with respect to the wedge is: Given m = 8 kg, M = 16 kg Assume all the surfaces shown in the figure to be frictionless.",
    img(20, 12, (460, 1175, 740, 1300), "a wedge of mass M with a vertical left face and a 30 degree angle at its lower right corner, sliding to the left on a horizontal surface (arrow to the left); a block of mass m slides down the inclined face (arrow down the slope)")),
  opts(r"\(\frac{4}{3}g\)", r"\(\frac{6}{5}g\)", r"\(\frac{3}{5}g\)", r"\(\frac{2}{3}g\)"),
  ["D"],
  p(img(20, 13, (170, 185, 390, 320), "the wedge m1 with its 30 degree angle at the right and a block m2 on the slope: the normal force N on the block, the block's acceleration a2 down the slope relative to the wedge, the pseudo force m2 a1 on the block, and the wedge's acceleration a1 to the left"),
    r"\(N\cos 60^\circ = Ma_1 = 16a_1\)",
    r"\(\Rightarrow N = 32a_1\)",
    r"\(\perp\) to incline",
    r"\(N = 8g\cos 30^\circ - 8a_1\sin 30^\circ \Rightarrow 32a_1 = 4\sqrt{3}g - 4a_1\)",
    r"\(\Rightarrow a_2 = \frac{\sqrt{3}}{9}g\)",
    "Alone incline",
    r"\(8g\sin 30^\circ + 8a_1\cos 30^\circ = ma_2 = 8a_2\)",
    r"\(a_2 = g\times\frac{1}{2} + \frac{\sqrt{3}}{9}g\cdot\frac{\sqrt{3}}{2} = \frac{2g}{3}\)"),
  note="In the working, a<sub>2</sub> is first found as the wedge's acceleration \\(\\frac{\\sqrt{3}}{9}g\\) (the same symbol is then used for the block relative to the wedge, which comes out as \\(\\frac{2g}{3}\\)); this is as printed. The answer key is (4).")

at(13)

q(21, "Mechanical Properties of Solids",
  p(r"A steel rod with \(y = 2.0\times 10^{11}\) Nm<sup>&minus;2</sup> and \(\alpha = 10^{-5}\) &deg;C<sup>&minus;1</sup> of length 4 m and area of cross-section 10 cm<sup>2</sup> is heated from 0&deg;C to 400&deg;C without being allowed to extend. The tension produced in the rod is \(x\times 10^5\) N where the value of x is_____."),
  [],
  {"value": 8, "tolerance": 0},
  p(r"Thermal force \(F = Ay\alpha\Delta T\)",
    r"\(F = (10\times 10^{-4})\times(2\times 10^{11})(10^{-5})(400)\)",
    r"\(F = 8\times 10^{-5}\) N",
    r"\(\Rightarrow x = 8\)"),
  note=NUM_NOTE + " The working prints \\(F = 8\\times 10^{-5}\\) N; the product it gives is \\(8\\times 10^{5}\\) N.")

q(22, "Work, Energy and Power",
  p(r"An engine is attached to a wagon through a shock absorber of length 1.5 m. The system with a total mass of 40000 kg is moving with a speed of 72 kmh<sup>&minus;1</sup> when the brakes are applied to bring it to rest. In the process of the system being brought to rest, the spring of the shock absorber gets compressed by 1.0 m. If 90% of energy of the wagon is lost due to friction the spring constant is_______\(\times 10^5\) N/m."),
  [],
  {"value": 16, "tolerance": 0},
  p(r"Work \(= \Delta\)K. E.",
    r"\(W_{friction} + W_{spring} = 0 - \frac{1}{2}mv^2\)",
    r"\(-\frac{90}{100}\left(\frac{1}{2}mv^2\right) + W_{spring} = -\frac{1}{2}mv^2\)",
    r"\(W_{spring} = -\frac{10}{100}\times\frac{1}{2}mv^2\)",
    r"\(-\frac{1}{2}kx^2 = -\frac{1}{20}mv^2 \Rightarrow k = \frac{40000\times(20)^2}{10\times(1)^2} = 16\times 10^5\)"),
  note=NUM_NOTE)

at(14)

q(23, "Gravitation",
  p(r"Two satellites revolve around a planet in coplanar circular orbits in anticlockwise direction Their period of revolutions are 1 hour and 8 hours respectively. The radius of the orbit of nearer satellite is \(2\times 10^3\) km. The angular speed of the farther satellite as observed from the nearer satellite at the instant when both the satellites are closest is \(\frac{\pi}{x}\) rad h<sup>&minus;1</sup> where x is _____."),
  [],
  {"value": 3, "tolerance": 0},
  p(r"\(T_1 = 1\) hour",
    r"\(\Rightarrow \omega_1 = 2\pi\) rad/hour",
    r"\(T_2 = 8\) hours",
    r"\(\Rightarrow \omega_2 = \frac{\pi}{4}\) rad/hour",
    r"\(R_1 = 2\times 10^3\) km,",
    r"As \(T^2 \propto R^3\)",
    r"\(\Rightarrow \left(\frac{R_2}{R_1}\right)^3 = \left(\frac{T_2}{T_1}\right)^2 \Rightarrow \frac{R_2}{R_1} = \left(\frac{1}{8}\right)^{2/3} = 4 \Rightarrow R = 8\times 10^3\) km",
    r"\(V_1 = \omega_1R_1 = 4\pi\times 10^3\) km/h",
    r"\(V_2 = \omega_2R_2 = 2\pi\times 10^3\) km/h",
    r"Relative \(\omega = \frac{V_1 - V_2}{R_2 - R_1} = \frac{2\pi\times 10^3}{6\times 10^3}\)",
    r"\(\frac{\pi}{3}\) rad/hour",
    r"\(x = 3\)"),
  note=NUM_NOTE + r" The working finds the ratio of the radii as \(\left(\frac{1}{8}\right)^{2/3} = 4\), which is \(\left(8\right)^{2/3}\) with the exponent inverted, as printed.")

q(24, "Kinetic Theory",
  p(r"The average translational kinetic energy of N<sub>2</sub> gas molecules at________&deg;C becomes equal to the K.E. of an electron accelerated from rest through a potential difference of 0.1 volt.",
    r"(Given \(k_B = 1.38\times 10^{-23}\) J/K)(Fill the nearest integer)"),
  [],
  {"value": 500, "tolerance": 0},
  p("Given",
    "Translation K.E. of N<sub>2</sub> = K.E of electron",
    r"\(\frac{3}{2}kT = eV\)",
    r"\(\frac{3}{2}\times 1.38\times 10^{-3}T = 1.6\times 10^{-19}\times 0.1 \Rightarrow T = 773\) K",
    r"\(T = 773 - 273 = 500^\circ\)C"),
  note=NUM_NOTE + " The working prints \\(1.38\\times 10^{-3}\\) where it should be \\(1.38\\times 10^{-23}\\), and the right-hand side as \\(1.6\\times 10^{-19}\\times 0.1\\) J; the answer is not affected.")

at(15)

q(25, "System of Particles and Rotational Motion",
  p("A 2 kg steel rod of length 0.6 m is clamped on a table vertically at its lower end and is free to rotate in vertical plane. The upper end is pushed so that the rod falls under gravity. Ignoring the friction due to clamping at its lower end, the speed of the free end when it passes through its lowest position is _____ms<sup>&minus;1</sup>. (Take g = 10 ms<sup>&minus;2</sup>)"),
  [],
  {"value": 6, "tolerance": 0},
  p(img(25, 15, (180, 670, 320, 1005), "a vertical rod hinged at a point near its lower end, shown upright (solid) and after falling through 180 degrees (dashed, pointing down) with angular velocity omega marked by an anticlockwise arc and the speed v of the free end marked by an arrow to the left"),
    r"\(mg\ell = \frac{1}{2}\frac{m\ell^2}{3}\omega^2\)",
    r"\(\omega = \sqrt{\frac{6g}{\ell}}\)",
    r"\(v = \ell\omega = \sqrt{3.6g} = 6\)"),
  note=NUM_NOTE)

q(26, "Electromagnetic Waves",
  p("A carrier wave with amplitude of 250 V is amplitude modulated by a sinusoidal base band signal of amplitude 150 V. The ratio of minimum amplitude to maximum amplitude for the amplitude modulated wave is 50: x, then value of x is_____."),
  [],
  {"value": 200, "tolerance": 0},
  p(r"\(A_{max} = A_c + A_m = 250 + 150 = 400\)",
    r"\(A_{min} = A_c - A_m = 250 - 150 = 100\)",
    r"\(\frac{A_{min}}{A_{max}} = \frac{100}{400} = \frac{1}{4} = \frac{50}{200}\)",
    r"\(x = 200\)"),
  note=NUM_NOTE)

at(16)

q(27, "Current Electricity",
  p(r"A uniform heating wire of resistance 36 \(\Omega\) is connected across a potential difference of 240 V. The wire is then cut into half and a potential difference of 240 V is applied across each half separately. The ratio of power dissipation in first case to the total power dissipation in the second case would be 1 : x, where x is_____."),
  [],
  {"value": 4, "tolerance": 0},
  p(img(27, 16, (170, 515, 460, 830), "two circuits: the first, a battery V across a single resistor R; the second, a battery V across two resistors of R/2 in parallel, with powers P1 and P2 labelled on them"),
    r"\(P = V^2/R\)",
    r"\(P_1 = \frac{V^2}{R/2} \Rightarrow P_2 = \frac{V^2}{R/2} \Rightarrow P_1 + P_2 = \frac{4V^2}{R}\)",
    r"Now \(\frac{P_1+P_2}{P} = \frac{4V^2/R}{V^2/R} = 4\)"),
  note=NUM_NOTE)

q(28, "Wave Optics",
  p("The width of one of the two slits in a Young's double slit experiment is three times the other slit. If the amplitude of the light coming from a slit is proportional to the slit-width, the ratio of minimum to maximum intensity in the interference pattern is x : 4 where x is_____."),
  [],
  {"value": 1, "tolerance": 0},
  p(r"Amplitude is proportional to slit width, so the amplitudes are in the ratio \(A_1 : A_2 = 3 : 1\).",
    r"\(\frac{I_{min}}{I_{max}} = \frac{\left(A_1-A_2\right)^2}{\left(A_1+A_2\right)^2} = \left[\frac{3-1}{3+1}\right]^2 = \frac{1}{4} = \frac{x}{4}\)",
    r"\(x = 1\) Ans."),
  key="Verified on review (printed key: 16)",
  note=NUM_NOTE + " The printed answer 16 comes from treating intensity as proportional to slit width and equating Imax/Imin = 4 to x/4. With amplitudes in the ratio 3 : 1 as stated, Imin : Imax = (3-1)^2 : (3+1)^2 = 1 : 4, so x = 1; the solution has been corrected. (The Hindi version says 'nine times', a translation slip.)")

at(17)

q(29, "Thermodynamics",
  p(r"The temperature of 3.00 mol of an ideal diatomic gas is increased by 40.0&deg;C without changing the pressure of the gas. The molecules in the gas rotate but do not oscillate. If the ratio of change in internal energy of the gas to the amount of work done by the gas is \(\frac{x}{10}\). Then the value of x (round off to the nearest) is_____. (Given R = 8.31 J mol<sup>&minus;1</sup> K<sup>&minus;1</sup>)"),
  [],
  {"value": 25, "tolerance": 0},
  p(r"\(\frac{\Delta U}{W} = \frac{\frac{5}{2}nR\Delta T}{nR\Delta T} = \frac{5}{2} = \frac{25}{10}\)",
    r"So, \(x = 25\)"),
  note=NUM_NOTE)

q(30, "Laws of Motion",
  p(r"When a body slides down from rest along a smooth incline plane making an angle of 30&deg; with the horizontal, it takes time T. When the same body slides down from the rest along a rough inclined plane making the same angle and through the same distance, it takes time \(\alpha T\), where \(\alpha\) is a constant greater than 1. The co-efficient of friction between the body and the rough plane is \(\frac{1}{\sqrt{x}}\left(\frac{\alpha^2-1}{\alpha^2}\right)\) where x =_____."),
  [],
  {"value": 3, "tolerance": 0},
  p("On smooth incline",
    r"\(a = g\sin 30^\circ\)",
    r"by \(S = ut + \frac{1}{2}at^2\)",
    r"\(S = \frac{1}{2}\frac{g}{2}T^2 = \frac{g}{4}T^2\) ………….(i)",
    "On rough incline",
    r"\(a = g\sin 30^\circ - \mu g\cos 30^\circ\)",
    r"by \(S = ut + \frac{1}{2}at^2\)",
    r"\(S = \frac{1}{4}g\left(1-\sqrt{3}\mu\right)(\alpha T)^2\) ………….(ii)",
    "By (i) and (ii)",
    r"\(\frac{1}{4}gT^2 = \frac{1}{4}g\left(1-\sqrt{3}\mu\right)\alpha^2T^2\)",
    r"\(\Rightarrow 1 - \sqrt{3}\mu = \frac{1}{\alpha^2} \Rightarrow \mu = \left(\frac{\alpha^2-1}{\alpha^2}\right)\frac{1}{\sqrt{3}}\)",
    r"\(\Rightarrow x = 3.00\)"),
  note=NUM_NOTE)

paper.save()
