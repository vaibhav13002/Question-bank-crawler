"""30 Jan 2023 Shift 2, Physics (Q1-Q30), from Resonance's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2023-01-30-s2-phy")
q, img, at = paper.q, paper.img, paper.at

at(2)

q(1, "Units and Measurement",
  p("Match list I with List II :",
    "<table><tr><th></th><th>List-I</th><th></th><th>List-II</th></tr>"
    r"<tr><td>(A)</td><td>Torque</td><td>I</td><td>\(\mathrm{kg\,m^{-1}\,s^{-2}}\)</td></tr>"
    r"<tr><td>(B)</td><td>Energy density</td><td>II.</td><td>\(\mathrm{kg\,m\,s^{-1}}\)</td></tr>"
    r"<tr><td>(C)</td><td>Pressure gradient</td><td>III.</td><td>\(\mathrm{kg\,m^{-2}\,s^{-2}}\)</td></tr>"
    r"<tr><td>(D)</td><td>Impulse</td><td>IV.</td><td>\(\mathrm{kg\,m^{2}\,s^{-2}}\)</td></tr></table>",
    "Choose the correct answer from the options given below :"),
  opts("A-IV, B-I, C-III, D-II", "A-I, B-IV, C-III, D-II", "A-IV, B-III, C-I, D-II", "A-IV, B-I, C-II, D-III"),
  ["A"],
  None)

q(2, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p("The output Y for the inputs A and B of circuit is given by",
    img(2, 2, (430, 470, 780, 575), "logic circuit with inputs A and B: a NAND gate fed by A and B, whose output goes to two further NAND gates (one with A, one with B), and the outputs of those two feed a final NAND gate giving Y = Output"),
    "Truth table of the shown circuit is"),
  opts("<table><tr><th>A</th><th>B</th><th>Y</th></tr><tr><td>0</td><td>0</td><td>0</td></tr><tr><td>0</td><td>1</td><td>1</td></tr><tr><td>1</td><td>0</td><td>1</td></tr><tr><td>1</td><td>1</td><td>0</td></tr></table>",
       "<table><tr><th>A</th><th>B</th><th>Y</th></tr><tr><td>0</td><td>0</td><td>1</td></tr><tr><td>0</td><td>1</td><td>1</td></tr><tr><td>1</td><td>0</td><td>1</td></tr><tr><td>1</td><td>1</td><td>0</td></tr></table>",
       "<table><tr><th>A</th><th>B</th><th>Y</th></tr><tr><td>0</td><td>0</td><td>0</td></tr><tr><td>0</td><td>1</td><td>1</td></tr><tr><td>1</td><td>0</td><td>1</td></tr><tr><td>1</td><td>1</td><td>1</td></tr></table>",
       "<table><tr><th>A</th><th>B</th><th>Y</th></tr><tr><td>0</td><td>0</td><td>1</td></tr><tr><td>0</td><td>1</td><td>0</td></tr><tr><td>1</td><td>0</td><td>0</td></tr><tr><td>1</td><td>1</td><td>1</td></tr></table>"),
  ["A"],
  p("We can write this by using demorgn theorem",
    img(2, 2, (170, 865, 600, 1065), "the same circuit redrawn with node labels: the first NAND gives the complement of (A.B) and feeds the other two NAND gates, whose outputs are the complement of (A.(complement of A.B)) and the complement of ((complement of A.B).B); these feed the final NAND giving y"),
    r"\(y = \left(\overline{\overline{A.\overline{AB}}}\right) + \left(\overline{\overline{\overline{AB}.B}}\right)\) as \(\overline{\overline{x}} = x\)",
    r"\(y = \left(A.\overline{AB}\right) + \left(\overline{AB}.B\right) = A\left(\overline{A} + \overline{B}\right) + \left(\overline{A} + \overline{B}\right).B = A.\overline{A} + A.\overline{B} + \overline{A}.B + \overline{B}.B\)",
    "<table><tr><th>A</th><th>B</th><th>\\(\\overline{AB}\\)</th><th>\\(A.\\overline{AB}\\)</th><th>\\(\\overline{AB}.B\\)</th><th>y</th></tr>"
    "<tr><td>0</td><td>0</td><td>1</td><td>0</td><td>0</td><td>0</td></tr>"
    "<tr><td>0</td><td>1</td><td>1</td><td>0</td><td>1</td><td>1</td></tr>"
    "<tr><td>1</td><td>0</td><td>1</td><td>1</td><td>0</td><td>1</td></tr>"
    "<tr><td>1</td><td>1</td><td>0</td><td>0</td><td>0</td><td>0</td></tr></table>"))

at(3)

q(3, "Nuclei",
  p(r"Given below are two statements : One is labelled as <strong>Assertion A</strong> and the other is labelled as <strong>Reason R</strong>",
    r"<strong>Assertion A :</strong> The nuclear density of nuclides \({}^{10}_{5}\mathrm{B}\), \({}^{6}_{3}\mathrm{Li}\), \({}^{56}_{26}\mathrm{Fe}\), \({}^{20}_{10}\mathrm{Ne}\) and \({}^{200}_{83}\mathrm{Bi}\) can be arranged as \(\rho^{N}_{Bi} \gt \rho^{N}_{Fe} \gt \rho^{N}_{Ne} \gt \rho^{N}_{B} \gt \rho^{N}_{Li}\).",
    r"<strong>Reason :</strong> The radius R of nucleus is related to its mass number A as \(R = R_0A^{1/3}\), where \(R_0\) is a constant.",
    "In the light of the above statements, choose the correct answer from the options given below :"),
  opts("Both A and R are true and R is the correct explanation of A", "A is false but R is true",
       "Both A and R are true but R is NOT the correct explanation of A", "A is true but R is false"),
  ["B"],
  p("Nuclear density is same for all nucleus."))

q(4, "Electrostatic Potential and Capacitance",
  p(r"As shown in the figure, a point charge Q is placed at the centre of conducing spherical shell of inner radius a and outer radius b. The electric field due to charge Q in three different regions I, II and III is given by (I : r &lt; a, II : a &lt; r, b, III : r &gt; b)",
    img(4, 3, (490, 595, 700, 735), "point charge Q at the centre O of a thick conducting spherical shell: region I inside inner radius a, region II within the shell material (hatched) out to outer radius b, region III outside")),
  opts(r"\(E_I = 0,\ E_{II} = 0,\ E_{III} = 0\)", r"\(E_I \neq 0,\ E_{II} = 0,\ E_{III} = 0\)",
       r"\(E_I = 0,\ E_{II} = 0,\ E_{III} \neq 0\)", r"\(E_I \neq 0,\ E_{II} = 0,\ E_{III} \neq 0\)"),
  ["D"],
  p("Electric field inside conducing material is zero."))

q(5, "Gravitation",
  p(r"An object is allowed to fall from a height R above the earth, where R is the radius of earth. Its velocity when it strikes the earth's surface, ignoring air resistance, will be"),
  opts(r"\(\sqrt{gR}\)", r"\(2\sqrt{gR}\)", r"\(\sqrt{2gR}\)", r"\(\sqrt{\frac{gR}{2}}\)"),
  ["A"],
  p(img(5, 3, (170, 1035, 330, 1250), "mass m at point A at height Re above the earth's surface; point B on the surface, a further Re from the centre M"),
    r"By energy conservation, \(PE_A + KE_A = PE_B + KE_B\)",
    r"\(\frac{-GMm}{2R} + 0 = \frac{-GMm}{R} + \frac{1}{2}mV^2 \Rightarrow \frac{GMm}{2R} = \frac{1}{2}mV^2\)",
    r"\(V = \sqrt{\frac{GM}{R}} \Rightarrow\) We know \(GM = gR^2 \Rightarrow V = \sqrt{\frac{gR^2}{R}} \Rightarrow V = \sqrt{gR}\)"))

at(4)

q(6, "Oscillations",
  p(r"For a simple harmonic motion in a mass spring system shown, the surface is frictionless. When the mass of the block is 1 kg, the angular frequency is \(\omega_1\). When the mass block is 2 kg the angular frequency is \(\omega_2\). The ratio \(\omega_2/\omega_1\) is",
    img(6, 4, (505, 225, 670, 305), "a block attached to a wall by a horizontal spring on a frictionless surface")),
  opts(r"\(\sqrt{2}\)", "1/2", "2", r"\(\frac{1}{\sqrt{2}}\)"),
  ["D"],
  p("For SHM",
    r"\(\omega^2 = K/m\)",
    r"\(\omega = \sqrt{\frac{K}{m}} \Rightarrow \omega \propto \sqrt{\frac{1}{m}}\)",
    r"\(\frac{\omega_2}{\omega_1} = \sqrt{\frac{m_1}{m_2}} = \frac{1}{\sqrt{2}}\)"))

q(7, "Mechanical Properties of Solids",
  p(r"A force is applied to a steel wire A, rigidly clamped at one end. As a result elongation in the wire is 0.2 mm. If same force is applied to another steel wire B of double the length and a diameter 2.4 times that of the wire A, the elongation in the wire B will be (wires having uniform circular cross sections)"),
  opts(r"\(2.77 \times 10^{-2}\) mm", r"\(6.9 \times 10^{-2}\) mm", r"\(6.06 \times 10^{-2}\) mm", r"\(3.0 \times 10^{-2}\) mm"),
  ["B"],
  p(r"We know \(\Delta L = \frac{FL}{AY}\)",
    r"\(\Delta L_1 = \frac{FL_1}{A_1Y} = 0.2\) mm \(\ \ldots.(1)\)",
    r"\(\Delta L_2 = \frac{FL_2}{A_2Y}\ \ \ldots..(2)\)",
    "Equation (2)/(1)",
    r"\(\frac{\Delta L_2}{\Delta L_1} = \frac{L_2}{A_2} \times \frac{A_1}{L_1}\)",
    r"\(\frac{\Delta L_2}{\Delta L_1} = \frac{2L}{\frac{\pi}{4}(2.4d)^2} \times \frac{\frac{\pi}{4}d^2}{L}\)",
    r"\(\Delta L_2 = 0.06944\) mm \(\Rightarrow 6.944 \times 10^{-2}\) mm"))

at(5)

q(8, "Laws of Motion",
  p(r"A machine gun of mass 10 kg fires 20 g bullets at the rate of 180 bullets per minute with a speed of 100 ms<sup>-1</sup> each. The recoil velocity of the gun is :"),
  opts("0.6 m/s", "2.5 m/s", "1.5 m/s", "0.02 m/s"),
  ["A"],
  p("Number of bullets fired per second = 180/60 = 3",
    "By momentum conservation",
    r"\(M_GV_G = -M_BV_B\)",
    r"\(M_B = 3 \times 20 = 60\) gm",
    r"\(10 \times V_G = 60 \times 10^{-3} \times 100\)",
    r"\(V_G = 0.6\) m/s"))

q(9, "Moving Charges and Magnetism",
  p(r"A current carrying rectangular loop PQRS is made of uniform wire. The length PR = QS = 5 cm and PQ = RS = 100 cm. if ammeter current reading changes from I to 2I, the ratio of magnetic forces per unit length on the wire PQ due to wire RS in the two cases respectively \(\left(f^{I}_{PQ} : f^{2I}_{PQ}\right)\)",
    img(9, 5, (440, 495, 740, 615), "rectangular loop with corners P (top left), Q (top right), R (bottom left), S (bottom right); current I enters at P-R side and leaves from Q through an ammeter A")),
  opts("1 : 5", "1 : 3", "1 : 2", "1 : 4"),
  ["D"],
  p(r"Length of PQ \(\gg\) Length of PR",
    r"\(f^{I}_{PQ} = \frac{\mu_0\left(\frac{I}{2}\right)\left(\frac{I}{2}\right)}{2\pi d}\ \ \ldots.(1)\)",
    r"\(f^{2I}_{PQ} = \frac{\mu_0 I.I}{2\pi d}\ \ \ldots.(2)\)",
    "From equation (1) & (2)",
    r"\(f^{I}_{PQ} : f^{2I}_{PQ} = 1 : 4\)"))

q(10, "Kinetic Theory",
  p(r"A flask coins hydrogen and oxygen in the ratio of 2 : 1 by mass at temperature 27\(^\circ\)C. The ratio of average kinetic energy per molecule of hydrogen and oxygen respectively is :"),
  opts("2 : 1", "1 : 4", "1 : 1", "4 : 1"),
  ["C"],
  p(r"Average Kinetic Energy per molecule = \(\frac{3}{2}k_BT\)",
    "As both gases are at same temperature Average Kinetic Energy per molecule will be same for both."))

q(11, "Moving Charges and Magnetism",
  p(r"A shown in the figure, a current of 2A flowing in an equilateral triangle of side \(4\sqrt{3}\) cm. The magnetic field at the centroid O of the triangle is :",
    img(11, 5, (520, 1195, 660, 1325), "equilateral triangle carrying a current of 2 A, with arrows showing the current going round it, and the centroid O marked inside"),
    "(Neglect the effect of earth's magnetic field)"),
  opts(r"\(4\sqrt{3} \times 10^{-4}\) T", r"\(\sqrt{3} \times 10^{-4}\) T", r"\(4\sqrt{3} \times 10^{-5}\) T", r"\(3\sqrt{3} \times 10^{-5}\) T"),
  ["D"],
  p(r"\(\tan 30^\circ = \frac{d}{2\sqrt{3}}\)",
    r"\(\frac{1}{\sqrt{3}} = \frac{d}{2\sqrt{3}}\), \(d = 2\) cm \(= 2 \times 10^{-2}\) m",
    img(11, 6, (650, 180, 850, 350), "the triangle with the centroid joined to a vertex and to the foot of the perpendicular on a side: side 2 root 3, perpendicular distance d, angles 30 and 60 degrees marked"),
    r"\(B_{net} = B_1 + B_2 + B_3\ (\odot)\)",
    r"But \(B_1 = B_2 = B_3 = B\)",
    r"Between : \(B = \frac{3 \times \mu_0 i}{4\pi d}\left[\sin 60^\circ + \sin 60^\circ\right]\)",
    r"\(= \frac{3 \times 10^{-7} \times 2}{2 \times 10^{-2}}\left[\sin 60^\circ + \sin 60^\circ\right] = 3\sqrt{3} \times 10^{-5}\) T"))

at(6)

q(12, "Laws of Motion",
  p(r"A block of \(\sqrt{3}\) kg is attached to a string whose other end is attached to the wall. An unknown force F is applied so that the string makes an angle of 30\(^\circ\) with the wall. The tension T is :",
    img(12, 6, (480, 555, 700, 820), "a block of root 3 kg hanging from a knot; a string of tension T runs from the knot up to the wall at 30 degrees to the wall, and a horizontal force F acts at the knot")),
  opts("25 N", "15 N", "10 N", "20N"),
  ["D"],
  p(r"\(T\cos 30^\circ = \sqrt{3}\,g\)",
    r"\(T \times \frac{\sqrt{3}}{2} = \sqrt{3}\,g\); \(T = 20\) N"))

q(13, "Current Electricity",
  p(r"The equivalent resistance between A and B is ________________",
    img(13, 6, (460, 1035, 720, 1305), "resistor network between A (left) and B (right): top branch 1.5 ohm and 0.5 ohm with 12 ohm below it, 8 ohm and 2 ohm on the left crossing 4 ohm and 6 ohm on the right, a 6 ohm resistor below, and 1 ohm and 1 ohm at the bottom")),
  opts(r"\(\frac{2}{3}\ \Omega\)", r"\(\frac{3}{2}\ \Omega\)", r"\(\frac{1}{3}\ \Omega\)", r"\(\frac{1}{2}\ \Omega\)"),
  ["A"],
  p(img(13, 7, (180, 155, 1050, 470), "the network redrawn: the 1.5 and 0.5 ohm resistors in series make 2 ohm, in parallel with 12 ohm, then 8 ohm parallel 2 ohm = 16/10 ohm in series with 4 ohm parallel 6 ohm = 24/10 ohm, then 6 ohm, and 1 and 1 ohm in series make 2 ohm; all these branches between A and B"),
    img(13, 7, (180, 480, 600, 790), "equivalent circuit: resistors of 2, 12, 4, 6 and 2 ohm all in parallel between A and B"),
    r"\(\frac{1}{R_{eq}} = \frac{1}{2} + \frac{1}{12} + \frac{1}{4} + \frac{1}{6} + \frac{1}{2}\); \(R_{eq} = 2/3\ \Omega\)"))

at(7)

q(14, "Thermodynamics",
  p("Other is labelled as Reason R",
    r"<strong>Assertion A :</strong> Efficiency of a reversible heat engine will be highest at \(-273^\circ\)C temperature of cold reservoir.",
    r"<strong>Reason R :</strong> The efficiency of Carnot's engine depends not only on temperature of cold reservoir but it depends on the temperature of hot reservoir too and is given as \(\eta = \left(1 - \frac{T_2}{T_1}\right)\)",
    "In the light of the above statements, choose the correct answer from the options given below :"),
  opts("A is true but R is false", "Both A and R are true and R is the correct explanation",
       "Both A and R are true but R is NOT the correct explanation of A", "A is false but R is true"),
  ["B"],
  p(r"\(\eta = 1 - \frac{T_{sink}}{T_{source}}\)",
    r"Given that \(T_{sink} = -273^\circ\mathrm{C} = 0\) K",
    r"\(\eta = 1 - \frac{0}{T}\); \(\eta = 1\)",
    r"So, efficiency is maximum at \(T_{sink} = -273^\circ\mathrm{C}\)"),
  note="The printed question begins mid-sentence (\"Other is labelled as Reason R\"); the opening line of the statement is missing in the source. It does not affect the answer.")

at(8)

q(15, "Dual Nature of Radiation and Matter",
  p(r"An electron accelerated through a potential difference \(V_1\) has a de-Broglie wavelength of \(\lambda\). When the potential is changed to \(V_2\), its de-Broglie wavelength increases by 50%. The value of \((V_1/V_2)\) is equal to"),
  opts("4", r"\(9/4\)", "3", r"\(3/2\)"),
  ["B"],
  p(r"\(\lambda_1 = \lambda,\ \lambda_2 = \lambda + \lambda \times \frac{50}{100} = 1.5\lambda\)",
    r"\(\lambda = \frac{h}{mv} = \frac{h}{\sqrt{2meV}}\ \ \ldots..(1)\)",
    r"\(\lambda \propto \frac{1}{\sqrt{V}} \Rightarrow \frac{\lambda}{1.5\lambda} = \sqrt{\frac{V_2}{V_1}} \Rightarrow \frac{2}{3} = \sqrt{\frac{V_2}{V_1}} \Rightarrow \frac{V_1}{V_2} = \frac{9}{4}\)"))

q(16, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p("Match List I with List II :",
    "<table><tr><th></th><th>List-I</th><th></th><th>List-II</th></tr>"
    "<tr><td>(A)</td><td>Attenuation</td><td>I</td><td>Combination of a receiver and transmitter.</td></tr>"
    "<tr><td>(B)</td><td>Transducer</td><td>II.</td><td>Process of retrieval of information from the carrier wave at receiver</td></tr>"
    "<tr><td>(C)</td><td>Demodulation</td><td>III.</td><td>Convert one form of energy into another</td></tr>"
    "<tr><td>(D)</td><td>Repeater</td><td>IV.</td><td>Loss of strength of a signal while propagating through a medium.</td></tr></table>"),
  opts("A-II, B-III, C-IV, D-I", "A-IV, B-III, C-II, D-I", "A-I, B-II, C-III, D-IV", "A-IV, B-III, C-I, D-II"),
  ["B"],
  None)

q(17, "Alternating Current",
  p(r"In the given circuit, rms value of current (\(I_{rms}\)) through the resistor R is",
    img(17, 8, (410, 765, 790, 965), "series circuit: inductor with X_L = 200 ohm, capacitor with X_C = 100 ohm and resistor R = 100 ohm, connected to an AC source with V_rms = 200 root 2 volt")),
  opts(r"\(\frac{1}{2}\) A", "20A", "2A", r"\(2\sqrt{2}\) A"),
  ["C"],
  p(r"\(I_{RMS} = \frac{V_{RMS}}{Z}\)",
    r"\(Z = \sqrt{R^2 + (X_L - X_C)^2} = \sqrt{100^2 + (200 - 100)^2} = 100\sqrt{2}\)",
    r"\(I_{RMS} = \frac{200\sqrt{2}}{100\sqrt{2}} = 2\) A"))

q(18, "Motion in a Straight Line",
  p("A vehicle travels 4 km with speed of 3 km/h and another 4 km with speed of 5 km/h, then its average speed is"),
  opts("3.75 km/h", "4.25 km/h", "3.50 km/h", "4.00 km/h"),
  ["A"],
  p(r"Average speed = \(\frac{2V_1V_2}{V_1 + V_2} = \frac{2 \times 3 \times 5}{3 + 5} = \frac{15}{4}\) km/hr = 3.75 km/h"))

at(9)

q(19, "Ray Optics and Optical Instruments",
  p(r"A thin prism \(P_1\) with an angle 6\(^\circ\) and made of glass of refractive index 1.54 is combined with another prims \(P_2\) made from glass of refractive index 1.72 to produce dispersion without average deviation. The angle of prism \(P_2\) is"),
  opts(r"\(7.8^\circ\)", r"\(4.5^\circ\)", r"\(6^\circ\)", r"\(1.3^\circ\)"),
  ["B"],
  p("As we know",
    r"\(S_1 + S_2 = 0\)",
    img(19, 9, (170, 340, 620, 510), "two thin prisms placed side by side with opposite orientation: P1 with apex angle 6 degrees and mu_A = 1.54, P2 with apex angle theta and mu_B = 1.72; a ray passes through both, with deviations delta_1 and delta_2 marked"),
    r"\(A(\mu_A - 1) - B(\mu_B - 1) = 0\)",
    r"\(6(1.54 - 1) - \theta(1.72 - 1) = 0\)",
    r"\(6 \times 0.54 - \theta \times 0.72 = 0\)",
    r"\(\Rightarrow \theta = \frac{6 \times 3}{4} = 4.5^\circ\)"))

q(20, "Electromagnetic Waves",
  p("A point source of 100W emits light with 5% efficiency. At a distance of 5 m from the source, the intensity produced by the electric field component is :"),
  opts(r"\(\frac{1}{40\pi}\ \frac{W}{m^2}\)", r"\(\frac{1}{10\pi}\ \frac{W}{m^2}\)", r"\(\frac{1}{20\pi}\ \frac{W}{m^2}\)", r"\(\frac{1}{2\pi}\ \frac{W}{m^2}\)"),
  ["A"],
  p(r"Total power emitted = \(100 \times \frac{5}{100} = 5\) W",
    r"Intensity = \(\frac{\text{Power}}{\text{Area}}\)",
    r"\(\frac{5}{4\pi \times 5^2} = I\); \(\frac{1}{20\pi}\ \frac{W}{m^2} = I\)",
    r"This intensity is due to both electric & magnetic field so, due electric field = \(\frac{1}{2} \times \frac{1}{20\pi}\ \frac{W}{m^2} = \frac{1}{40\pi}\ \frac{W}{m^2}\)"))

q(21, "Electric Charges and Fields",
  p(r"As shown in figure, a cuboid lies in a region with electric field \(E = 2x^2\hat{i} - 4y\hat{j} + 6\hat{k}\) N/C. The magnitude of charge within the cuboid is \(n\epsilon_0\) C. The value of n is __________ (if dimension of cuboid is \(1 \times 2 \times 3\ \mathrm{m^3}\))",
    img(21, 9, (470, 1160, 740, 1385), "cuboid with one corner at the origin (0,0,0) and the others at (1,0,0) along x, (0,2,0) along y and (0,0,3) along z")),
  [],
  {"value": 12, "tolerance": 0},
  p(img(21, 10, (190, 140, 570, 410), "the cuboid with the field components marked on its faces: E_x = 2x^2, E_y = 4y, E_z = 6; edge lengths 1 along x, 2 along y and 3 along z"),
    r"As \(\phi = \vec{E}.\vec{A}\), there are 6 surfaces so we will find it for every surface.",
    r"(i) face at \(x = 0\): \(\phi_{0x} = E_{x=0}.A \Rightarrow \phi_0 = 2(0)^2 \times 2 \times 3 = 0\)",
    r"(ii) face at \(x = 1\): \(\phi_{1x} = 2(1)^2 \times (3 \times 2) = 2 \times 6 = 12\)",
    r"(iii) face at \(y = 0\): \(\phi_{0y} = 0\) [\(\because E_{y=0} = 4 \times 0 = 0\)]",
    r"(iv) face at \(y = 2\): \(\phi_{2y} = -4 \times 2 \times 3 \times 1 = -24\) (negative sign: area vector &amp; \(\vec{E}\) are opposite)",
    r"(v) face at \(z = 0\), \(\phi = 6 \times 1 \times 2 = 12\)",
    r"(vi) face at \(z = 3\), \(\phi_{3z} = (6) \times 1 \times 2 = 12\)",
    r"\(\phi_{net} = \phi_{0x} + \phi_{1x} + \phi_{0y} + \phi_{2y} + \phi_{0z} + \phi_{3z} = 0 + 12 - 24 + 0 + 12 + 12\)",
    r"\(\phi_{net} = 12\)",
    r"as \(\phi_{net} = q/\epsilon_0 \Rightarrow q = 12\epsilon_0\)"),
  note="In the printed working the face at z = 0 is given +12, but its outward area vector points along -z, so that flux is -12 and the net flux comes to -12; the magnitude, and hence the answer 12, is unchanged.")

at(10)

q(22, "System of Particles and Rotational Motion",
  p(r"A uniform disc of mass 0.5 kg and radius r is projected with velocity 18 m/s at t = 0s on a rough horizontal surface. It starts off with a purely sliding motion at t = 0s. After 2s it acquires a purely rolling motion (see figure). The total kinetic energy of the disc after 2s will be ____ J (given, coefficient of friction is 0.3 and g = 10 m/s<sup>2</sup>)",
    img(22, 10, (420, 940, 780, 1055), "a disc moving at 18 m/s at t = 0 with no rotation, and the same disc at t = 2 s rolling without slipping")),
  [],
  {"value": 54, "tolerance": 0},
  p(r"\(-\mu N = ma\)",
    r"\(0.3 \times 0.5 \times 10 = 0.5a\)",
    r"\(a = 3\ \mathrm{m/s^2}\)",
    r"Velocity after 2 sec \(V' = 18 - 3 \times 2 = 12\) m/s",
    r"Kinetic energy after 2 sec \(K.E. = \frac{1}{2}mV'^2 + \frac{1}{2}I\omega^2\)",
    r"\(K.E. = \frac{1}{2}mV'^2 + \frac{1}{2}\frac{mR^2}{2}\left(\frac{V'}{R}\right)^2\)",
    r"\(K.E. = \frac{1}{2}mV'^2 + \frac{1}{4}mV'^2\)",
    r"\(K.E. = \frac{1}{2} \times 0.5 \times (12)^2 + \frac{1}{4} \times 0.5 \times (12)^2 = 54\) J"))

at(11)

q(23, "Thermal Properties of Matter",
  p(r"A faulty thermometer reads 5\(^\circ\)C in melting ice and 95\(^\circ\)C in steam. The correct temperature on absolute scale will be_________ K when the faulty thermometer reads 41\(^\circ\)C."),
  [],
  {"value": 313, "tolerance": 0},
  p(r"\(\frac{X - LFP}{UFP - LFP} = \) constant",
    r"\(\frac{41 - 5}{95 - 5} = \frac{t - 0}{100 - 0}\)",
    r"\(\frac{36}{90} = \frac{t}{100}\)",
    r"\(t = 40^\circ\)C",
    "in K, \\(t \\rightarrow 40 + 273\\)",
    r"\(t = 313\) K"))

q(24, "Work, Energy and Power",
  p(r"A body of mass 2 kg is initially at rest. It starts moving unidirectionally under the influence of a source of constant power P. Its displacement in 4s is \(\frac{1}{3}\alpha^2\sqrt{P}\) m. The value of \(\alpha\) will be_________"),
  [],
  {"value": 4, "tolerance": 0},
  p("Relation between displacement & time",
    r"\(x = \frac{2}{3}\sqrt{\frac{2P}{m}}\,t^{3/2}\)",
    r"\(x = \frac{2}{3}\sqrt{\frac{2P}{2}}\cdot 4^{3/2}\)",
    r"\(x = \frac{1}{3} \times 16\sqrt{P}\)",
    r"\(\alpha^2 = 16 \Rightarrow \alpha = 4\)"))

q(25, "Current Electricity",
  p(r"If the potential difference between B and D is zero, the value of x is \(1/n\ \Omega\). The value of n is ________",
    img(25, 11, (490, 920, 700, 1150), "bridge circuit with a battery across the left and right corners: upper arms 6 ohm in parallel with 3 ohm (left) and x ohm in parallel with 1 ohm (right) meeting at B at the top; lower arms 1 ohm in series with 2 ohm (left) and x ohm (right) meeting at D at the bottom")),
  [],
  {"value": 2, "tolerance": 0},
  p("If potential difference between B &amp; D is zero it will be work as wheat stone bridge",
    r"\(2 \times x = 3\left(\frac{x \times 1}{x + 1}\right)\)",
    r"\(2x^2 + 2x = 3x\)",
    r"\(2x^2 + 2x - 3x = 0\)",
    r"\(2x^2 - x = 0\); \(x(2x - 1) = 0\); \(x = 1/2\)",
    r"\(x = \frac{1}{n} = \frac{1}{2}\); \(n = 2\)"))

at(12)

q(26, "Motion in a Plane",
  p(r"A stone tied to 180 cm long string at its end is making 28 revolutions in horizontal circle in every minute. The magnitude of acceleration of stone is \(\frac{1936}{x}\ \mathrm{m\,s^{-2}}\). The value of x ____. (Take \(\pi = \frac{22}{7}\))"),
  [],
  {"value": 125, "tolerance": 0},
  p(r"\(V = R\omega = \frac{180}{100} \times \left(\frac{2\pi \times 28}{60}\right) = \left(\frac{132}{25}\right)\)",
    r"\(a = \frac{V^2}{R} = \left(\frac{132}{25}\right)^2 \times \frac{100}{180} = \frac{1936}{125}\ \mathrm{m/s^2}\)",
    r"\(\therefore\ x = 125\)"))

q(27, "Wave Optics",
  p(r"In a Young's double slit experiment, the intensities at two points, for the path differences \(\lambda/4\) and \(\lambda/3\) (\(\lambda\) being the wavelength of light used) are \(I_1\) and \(I_2\) respectively. If \(I_0\) denotes the intensity produced by each of the individual slits, then \(\frac{I_1 + I_2}{I_0} =\) _____."),
  [],
  {"value": 3, "tolerance": 0},
  p(r"\(I_1 = I_0 + I_0 + 2I_0\cos\left(\frac{2\pi}{\lambda} \times \frac{\lambda}{4}\right) = 2I_0\)",
    r"\(I_2 = I_0 + I_0 + 2I_0\cos\left(\frac{2\pi}{\lambda} \times \frac{\lambda}{3}\right) = I_0\)",
    r"\(\frac{I_1 + I_2}{I_0} = 3\)"))

q(28, "Electromagnetic Induction",
  p(r"In an ac generator, a rectangular coil of 100 turns each having area \(14 \times 10^{-2}\,\mathrm{m^2}\) is rotated at 360 rev./min. about an axis perpendicular to a uniform magnetic field of magnitude 3.0 T. The maximum value of the emf produced will be _____V."),
  [],
  {"value": 1584, "tolerance": 0},
  p(r"\(\varepsilon = NAB\omega\)",
    r"\(= 100 \times 14 \times 10^{-2} \times 3 \times 2\pi \times 360/60\)",
    "= 1584 Volt"))

q(29, "Oscillations",
  p(r"The velocity of a particle executing SHM varies with displacement (x) as \(4v^2 = 50 - x^2\). The time period of oscillations is \(\frac{x}{7}\) s. The value of x is ___________ (Take \(\pi = \frac{22}{7}\))"),
  [],
  {"value": 88, "tolerance": 0},
  p(r"\(4v^2 = 50 - x^2\)",
    "differentiate the equation w.r.t to time",
    r"\(\Rightarrow 8v\,dv/dt = -2x\,dx/dt\)",
    r"\(8v\,dv/dt = -2x.v\) (\(\because dx/dt = v\))",
    r"\(8\frac{dv}{dt} = -2x\) (\(\because dv/dt = d^2x/dt^2\))",
    r"\(8\frac{d^2x}{dt^2} = -2x\)",
    r"\(\frac{d^2x}{dt^2} + \frac{x}{4} = 0\)",
    r"Comparing with standard equation \(\omega = 1/2\)",
    r"\(\omega = 2\pi/T\)",
    r"\(T = \frac{2\pi}{\omega} = \frac{2\pi}{\frac{1}{2}}\)",
    r"\(T = 4\pi = 4 \times \frac{22}{7}\)",
    r"\(T = 88/7\)",
    r"\(x = 88\)"))

at(13)

q(30, "Nuclei",
  p(r"A radioactive nucleus decays by two different process. The half life of the first process is 5 minutes and that of the second process is 30 s. The effective half-life of the nucleus is calculated to be \(\frac{\alpha}{11}\) s. The value of \(\alpha\) is _____."),
  [],
  {"value": 300, "tolerance": 0},
  p(r"\(t_1 = 300\) sec &amp; \(t_2 = 30\) sec",
    "The effective half life",
    r"\(t_{1/2} = \frac{t_1 \times t_2}{t_1 + t_2} = \frac{300 \times 30}{330}\)",
    r"\(= \frac{300}{11}\)",
    r"\(\alpha = 300\)"))

paper.save()
