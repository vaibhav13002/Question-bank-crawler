"""29 Jan 2023 Shift 2, Physics (Q1-Q30), from Resonance's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2023-01-29-s2-phy")
q, img, at = paper.q, paper.img, paper.at

at(2)

q(1, "Moving Charges and Magnetism",
  p("The electric current in a circular coil of four turns produces a magnetic induction 32 T at its centre. The coil is unwound and is rewound into a circular coil of single turn, the magnetic induction at the centre of the coil by the same current will be:"),
  opts("8 T", "2 T", "4 T", "16 T"),
  ["B"],
  p(r"\(32 = \dfrac{4 \times \mu_0 I}{2\,\dfrac{\ell}{8\pi}}\ \ \ldots(1)\)",
    r"\(B = 1 \times \dfrac{\mu_0 I}{2 \times \dfrac{\ell}{2\pi}}\ \ \ldots(2)\)",
    r"From equation (1) &amp; (2): \(\dfrac{32}{B} = \dfrac{16}{1}\)",
    r"\(B = 2\ \mathrm{T}\)"))

q(2, "Electromagnetic Induction",
  p(r"A square loop of area 23 cm<sup>2</sup> has a resistance of 10 \(\Omega\). The loop is placed in uniform magnetic field of magnitude 40.0 T. The plane of loop is perpendicular to the magnetic field. The work done in pulling the loop out of the magnetic field slowly and uniformly in 1.0 sec, will be"),
  opts(r"\(5 \times 10^{-3}\) J", r"\(1.0 \times 10^{-4}\) J", r"\(2.5 \times 10^{-3}\) J", r"\(1.0 \times 10^{-3}\) J"),
  ["D"],
  p(r"\(\ell^2 = 25\ \mathrm{cm^2}\)",
    r"\(\ell = 5\)",
    r"\(V = \dfrac{5}{0.1} = 50,\ F = Bi\ell\)",
    r"\(F = B\,\dfrac{B\ell v}{R}\,\ell = \dfrac{B^2\ell^2 v}{R}\)",
    r"\(W = F\ell = \left(\dfrac{B^2\ell^2 v}{R}\right)\ell = \dfrac{40^2 \times (0.05 \times 0.05) \times 5 \times 0.05}{10} = \dfrac{40 \times 40 \times 625 \times 10^{-7}}{10} = 10^{-7}\)"),
  note="The working uses an area of 25 cm^2 (l = 5 cm) although the question prints 23 cm^2, and its last line prints 10^-7, which does not match the key (1.0 x 10^-3 J; with l = 5 cm, v = l/t = 0.05 m/s, emf = Blv = 0.1 V, W = emf^2 t / R = 1.0 x 10^-3 J). With the printed 23 cm^2: emf = 40 x 2.3e-3 / 1 = 0.092 V, W = 8.5 x 10^-4 J, nearest option 1.0 x 10^-3 J, so the key stands. Printed as in the source.")

q(3, "Electromagnetic Waves",
  p("Given below are two statements:",
    "<strong>Statement I :</strong> Electromagnetic waves are not deflected by electric and magnetic field.",
    r"<strong>Statement II :</strong> The amplitude of electric field and the magnetic field in electromagnetic waves are related to each other as \(E_0 = \sqrt{\dfrac{\mu_0}{\epsilon_0}}\,B_0\).",
    "In the light of the above statements, choose the correct answer from the options"),
  opts("Statement I is true but statement II is false", "Statement I is false but statement II is true",
       "Both statement I and Statement II are true", "Both statement I and Statement II are false"),
  ["A"],
  p(r"\(C = \dfrac{E_0}{B_0}\ ;\ \ E_0 = B_0 C = \dfrac{B_0}{\sqrt{\mu_0\epsilon_0}}\)"))

at(3)

q(4, "Dual Nature of Radiation and Matter",
  p(r"The ratio of de-Broglie wavelength of an \(\alpha\) particle and a proton accelerated from rest by the same potential is \(\dfrac{1}{\sqrt{m}}\), the value of m is"),
  opts("4", "16", "2", "8"),
  ["D"],
  p(r"\(\lambda = \dfrac{h}{\sqrt{2mE}} = \dfrac{h}{\sqrt{2mqV}}\)",
    r"\(\lambda_\alpha = \dfrac{h}{\sqrt{2 \times 4m \times 2eV}},\ \ \lambda_P = \dfrac{h}{\sqrt{2 \times m \times eV}}\)",
    r"\(\dfrac{\lambda_\alpha}{\lambda_P} = \dfrac{\sqrt{2 \times m \times eV}}{\sqrt{2 \times 4m \times 2eV}} = \dfrac{1}{2\sqrt{2}} = \dfrac{1}{\sqrt{8}} = \dfrac{1}{\sqrt{m}}\)",
    r"\(m = 8\)"))

q(5, "Ray Optics and Optical Instruments",
  p("A scientist is observing a bacteria through a compound microscope. For better analysis and to improve its resolving power he should. (Select the best option)"),
  opts("Decrease the focal length of the eye piece.", "Increase the wave length of the light",
       "Decrease the diameter of the objective lens", "Increase the refractive index of the medium between the object and objective lens"),
  ["D"],
  p(r"Resolving power (R.P.) \(= \dfrac{2\mu\sin\theta}{\lambda}\)",
    r"If \(\mu\uparrow\ \rightarrow\) R.P. \(\uparrow\)",
    r"R.P. \(\propto \mu\)"))

q(6, "Units and Measurement",
  p(r"The equation of a circle is given by \(x^2 + y^2 = a^2\), where a is the radius. If the equation is modified to change the origin other than (0, 0), then find out the correct dimensions of A and B in a new equation :",
    r"\(\left(x - At\right)^2 + \left(y - \dfrac{t}{B}\right)^2 = a^2\). The dimensions of t is given as [T<sup>-1</sup>]."),
  opts(r"A = [LT], B = [L<sup>-1</sup>T<sup>-1</sup>]", r"A = [L<sup>-1</sup>T], B = [LT<sup>-1</sup>]",
       r"A = [L<sup>-1</sup>T<sup>-1</sup>], B = [LT]", r"A = [L<sup>-1</sup>T<sup>-1</sup>], B = [LT<sup>-1</sup>]"),
  ["A"],
  p("Principle of homogeneity",
    r"Dimension of \([x] = [A][t]\)",
    r"\([L] = [A][T^{-1}]\)",
    r"\([A] = [LT]\)",
    r"Dimension of \([x]\) = Dimension of \(\left[\dfrac{t}{B}\right]\)",
    r"\([B] = \dfrac{[t]}{[x]} = [L^{-1}T^{-1}]\)"),
  key='Verified on review (printed key: option 1)',
  note='The source prints the new equation as (a - At)^2 (y - 1/B)^2 = a^2; restored to (x - At)^2 + (y - t/B)^2 = a^2, the form the printed working uses (with 1/B no option fits). Then [A] = [x]/[t] = [LT] and [B] = [t]/[y] = [L^-1 T^-1], option 1.')

at(4)

q(7, "Laws of Motion",
  p("A force acts for 20 s on a body of mass 20 kg, starting form rest, after which the force ceases and then body describes 50 m in the next 10 s. The value of force will be:"),
  opts("40 N", "20 N", "5 N", "10 N"),
  ["C"],
  p(r"\(F = 20 \times a\)",
    "The force acts for 20 s, then the 20 kg body moves 50 m in the next 10 s at constant velocity V.",
    r"\(V = \dfrac{50}{10} = 5\)",
    r"\(V = u + at\)",
    r"\(5 = 0 + a \times 20\)",
    r"\(a = \dfrac{1}{4},\ F = 20 \times \dfrac{1}{4} = 5\ \mathrm{N}\)"))

q(8, "Current Electricity",
  p("With the help potentiometer, we can determine the value of emf of a given cell. The sensitivity of the potentiometer is",
    "A. directly proportional to the length of the potentiometer wire",
    "B. directly proportional to the potential gradient of the wire",
    "C. inversely proportional to the potential gradient of the wire",
    "D. inversely proportional to the length of the potentiometer wire"),
  opts("B and D only", "A and C only", "A only", "C only"),
  ["B"],
  p(r"Sensitivity \(\propto \dfrac{1}{\text{Potential gradient}}\)",
    r"\(\propto \dfrac{1}{V/\ell}\ \Rightarrow\ \propto \dfrac{\ell}{V}\)"))

q(9, "Thermal Properties of Matter",
  p(r"Heat energy of 184 kJ is given to ice of mass 600 g at \(-12^\circ\) C. Specific heat of ice is 2222.3 J kg<sup>-1</sup> \({}^\circ\)C<sup>-1</sup> and latent heat of ice in 336 kJ/kg<sup>-1</sup>",
    "A. Final temperature of system will be 0\\(^\\circ\\)C.",
    "B. Final temperature of the system will be greater than 0\\(^\\circ\\)C.",
    "C. The final system will have a mixture of ice and water in the ratio of 5:1",
    "D. the final system will have a mixture of ice and water in the ratio of 1:5.",
    "E. The final system will have water only.",
    "Choose the correct answer from the options given below:"),
  opts("A and D only", "B and D only", "A and E only", "A and C only"),
  ["A"],
  p(r"Heat required to convert ice at \(-12^\circ\)C to ice at \(0^\circ\)C \(= \dfrac{600 \times 2222.3 \times 12}{1000}\)",
    r"\(= 16000\ \mathrm{J} = 16\ \mathrm{kJ}\)",
    r"Heat given \(= 184\) kJ",
    r"remaining heat \(= 184 - 16 = 168\) kJ",
    r"Amount of ice melt \(= \dfrac{168\ \mathrm{kJ}}{\text{Latent heat}} = \dfrac{168}{336}\) kg \(= 0.5\) kg",
    r"\(\dfrac{\text{Amount of water}}{\text{Amount of ice}} = \dfrac{500}{100} = \dfrac{5}{1}\ \Rightarrow\ \dfrac{M_{ice}}{M_{water}} = \dfrac{1}{5}\)"),
  note="The working prints 'Heat required ... = 1600 J = 16 kJ'; 600 x 2222.3 x 12 / 1000 is about 16000 J (= 16 kJ), written here as 16000 J.")

at(5)

q(10, "Motion in a Plane",
  p(r"An object moves at a constant speed along a circular path in a horizontal plane with centre at the origin. When the object is at x = +2 m, its velocity is \(-4\hat{j}\) m/s. The object's velocity (v) and acceleration (a) at x = -2 m will be"),
  opts(r"\(v = -4\hat{j}\) m/s, \(a = -8\hat{j}\) m/s<sup>2</sup>", r"\(v = 4\hat{i}\) m/s, \(a = 8\hat{j}\) m/s<sup>2</sup>",
       r"\(v = 4\hat{j}\) m/s, \(a = 8\hat{i}\) m/s<sup>2</sup>", r"\(v = -4\hat{j}\) m/s, \(a = 8\hat{i}\) m/s<sup>2</sup>"),
  ["C"],
  p("The object moves on a circle of radius 2 m about the origin; at (2, 0) the velocity is along \\(-\\hat{j}\\) (the object is moving clockwise) and the acceleration points towards the centre.",
    r"At \((2, 0)\): \(\vec{v} = -4\hat{j}\)",
    r"At \((-2, 0)\): \(\vec{v} = 4\hat{j}\)",
    r"\(\vec{a} = \dfrac{v^2}{r}\hat{i} = \dfrac{4^2}{2}\hat{i} = 8\hat{i}\ \ \Rightarrow\ \vec{a} = -2\hat{i}\)"),
  note="The last step of the working prints 'a = -2 i', which does not follow from the line before it (a = 8 i, the key's option 3). Printed as in the source.")

q(11, "Laws of Motion",
  p(r"The time taken by an object to slide down \(45^\circ\) rough inclined plane is n times as it takes to slide down a perfectly smooth \(45^\circ\) incline plane. The coefficient of kinetic friction"),
  opts(r"\(\sqrt{1 - \dfrac{1}{n^2}}\)", r"\(\sqrt{\dfrac{1}{1 - n^2}}\)", r"\(1 + \dfrac{1}{n^2}\)", r"\(1 - \dfrac{1}{n^2}\)"),
  ["D"],
  p(r"Smooth incline: acceleration \(g\sin\theta\); rough incline: acceleration \(g(\sin\theta - \mu\cos\theta)\); distance \(\ell\) in both.",
    r"\(\ell = \dfrac{1}{2}g\sin\theta\, t_1^2 = \dfrac{1}{2}g(\sin\theta - \mu\cos\theta)\, t_2^2\)",
    r"As \(t_2 = n t_1\)",
    r"\(1 = (1 - \mu)n^2\ \Rightarrow\ \mu = 1 - \dfrac{1}{n^2}\)"))

at(6)

q(12, "Work, Energy and Power",
  p("Identify the correct statements from the following:",
    "<strong>A.</strong> Work done by a man in lifting a bucket out of a well by means of a rope tied to the bucket is negative.",
    "<strong>B.</strong> Work done by gravitational force in lifting a bucket out of a well by a rope tied to the bucket is negative.",
    "<strong>C.</strong> Work done by friction on a body sliding down an inclined plane is positive.",
    "<strong>D.</strong> Work done by an applied force on a body moving on a rough horizontal plane with uniform velocity in zero.",
    "<strong>E.</strong> Work done by the air resistance on an oscillating pendulum in negative.",
    "Choose the correct answer from the options given below:"),
  opts("B, D and E only", "A and C only", "B and D only", "B and E only"),
  ["D"],
  p(r"\(W = FS\cos\theta\)"))

q(13, "Mechanical Properties of Fluids",
  p(r"A fully loaded boeing aircraft has a mass of \(5.0 \times 10^5\) kg. Its total wing area is 500 m<sup>2</sup>. It is in level flight with a speed of 1080 km/h. If the density of air \(\rho\) is 1.2 kg m<sup>-3</sup>, the fractional increase in the speed of the air on the upper surface of the wing relative to the lower surface in percentage will be. (g = 10 m/s<sup>2</sup>)"),
  opts("16", "8", "10", "6"),
  ["C"],
  p(r"\(P_1 + \dfrac{1}{2}\rho v^2 = P_2 + \dfrac{1}{2}\rho(v + \Delta v)^2\)",
    r"\(P_1 - P_2 = \dfrac{1}{2}\rho v^2\left[\left(1 + \dfrac{\Delta v}{v}\right)^2 - 1\right]\)",
    r"Lift force \((P_1 - P_2)A = mg\)",
    r"\(\dfrac{1}{2}\rho v^2\left[2\dfrac{\Delta v}{v}\right]A = mg\ ;\ \ \dfrac{\Delta v}{v} = \dfrac{mg}{\rho v^2 A}\)",
    r"\(\dfrac{\Delta v}{v} \times 100 = \dfrac{mg}{\rho v^2 A} \times 100 = \dfrac{5.4 \times 10^5 \times 10}{1.2 \times (300)^2 \times 500}\%\ = 10\%\)"),
  note="The working uses a mass of 5.4 x 10^5 kg, the question prints 5.0 x 10^5 kg (which gives 9.26 %, nearer to 10 than to 8, so the key stands). Printed as in the source.")

q(14, "Gravitation",
  p("The time period of a satellite of earth is 24 hours. If the separation between the earth and the satellite is decreased to one fourth of the previous value, then its new time period will become."),
  opts("12 hours", "6 hours", "4 hours", "3 hours"),
  ["D"],
  p(r"\(T^2 \propto R^3\)",
    r"\(\Rightarrow \left(\dfrac{T_1}{T_2}\right)^2 = \left(\dfrac{R_1}{R_2}\right)^3 \Rightarrow T_2 = T_1 \times \left(\dfrac{R_2}{R_1}\right)^{3/2} = 24\left(\dfrac{R_1}{4 \times R_1}\right)^{3/2}\)",
    r"\(T_2 = 24 \times \dfrac{1}{2^3} = 3\mathrm{h}\)"))

at(7)

q(15, "Electrostatic Potential and Capacitance",
  p(r"A point charge \(2 \times 10^{-2}\) is moved form P to S in a uniform electric field of 30 NC<sup>-1</sup> directed along positive x-axis. If coordinates of P and S are (1, 2, 0) m and (0, 0, 0) m respectively, the work done by electric field will be"),
  opts("600 mJ", "-1200 mJ", "-600 mJ", "1200 mJ"),
  ["C"],
  p("Field E along the positive x-axis; P is at (1, 2) and S is at (0, 0).",
    r"\(V_S > V_P\)",
    r"\(W_{electric} = q(V_S - V_P)\)",
    r"\(= -qES\)",
    r"\(= -2 \times 10^{-2} \times 30 \times 1 = -600\ \mathrm{mJ}\)"),
  note="The question prints the charge as '2 x 10^-2' with no unit (coulomb is meant, as the working shows).")

q(16, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p("For the given logic gates combination the correct truth table will be",
    img(16, 7, (385, 605, 790, 735), "logic circuit: input A goes through a NOT gate and input B through a second NOT gate, with the lines crossed so that each AND gate receives one inverted input and the other (uninverted) input; the two AND gates feed an OR gate with output X")),
  opts("A B X: 0 0 0; 0 1 1; 1 0 1; 1 1 0", "A B X: 0 0 0; 0 1 1; 1 0 1; 1 1 1",
       "A B X: 0 0 1; 0 1 0; 1 0 0; 1 1 0", "A B X: 0 0 1; 0 1 0; 1 0 1; 1 1 0"),
  ["A"],
  None,
  note="Options are truth tables, given here as rows 'A B X'. No solution is printed.")

q(17, "Nuclei",
  p(r"Substance A has atomic mass number 16 and half life of 1 day. Another substance B has atomic mass number 32 and half life of \(\dfrac{1}{2}\) day. If both A and B simultaneously start undergo radio activity at the same time with initial mass 320 g each, how many total atoms of A and B combined would be left after 2 days."),
  opts(r"\(3.38 \times 10^{24}\)", r"\(6.76 \times 10^{24}\)", r"\(1.69 \times 10^{24}\)", r"\(6.76 \times 10^{23}\)"),
  ["A"],
  p(r"\(N_1 = \dfrac{320}{16} \times N_A = 20N_A\)",
    r"\(N_2 = \dfrac{320}{32} \times N_A = 10N_A\)",
    r"\(N = N_1 e^{-\lambda_1 t} + N_2 e^{-\lambda_2 t}\)",
    r"\(= \dfrac{N_1}{4} + \dfrac{N_2}{16} = \dfrac{20N_A}{4} + \dfrac{10N_A}{16} = \dfrac{45}{8} \times N_A = \dfrac{45}{8} \times 6 \times 10^{23} = 3.38 \times 10^{24}\)"))

at(8)

q(18, "Alternating Current",
  p("For the given figure, choose the correct options:",
    img(18, 8, (335, 150, 865, 340), "two AC circuits, each with a 220 V source: circuit (a) has a 40 ohm resistor, a 50 mH inductor and a 0.5 microfarad capacitor in series; circuit (b) has only the 40 ohm resistor")),
  opts("The rums current in figure (a) is always equal to that in figure (b)", "The rms current in circuit (b) can be larger than that in (a)",
       "The rms current in circuit (b) can never be larger than that in (a)", "At resonance, current in (b) be less than that in (a)"),
  ["C"],
  p(r"\(Z_a = 40\)",
    r"\(Z_b = \sqrt{40^2 + (X_L - X_C)^2}\)",
    r"\(Z_b \ge Z_a\)",
    r"\(I_b \le I_a\)"),
  status='NEEDS_REVIEW',
  note="Still open: the figure in the source has no (a)/(b) labels. Check the figure in NTA's official paper: if (a) is the circuit with only the 40 ohm resistor and (b) the R-L-C circuit, option 3 is right (Z_b >= Z_a, so I_b <= I_a), as the key and working assume; if (a) is the R-L-C circuit, option 2 is right instead. Options 1 and 4 are wrong either way.")

q(19, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p("The modulation index for an A.M. wave having maximum and minimum peak-to-peak voltages of 14 mV and 6 mV respectively is-"),
  opts("0.6", "1.4", "0.4", "0.2"),
  ["C"],
  p(r"\(\mu = \dfrac{A_{max} - A_{min}}{A_{max} + A_{min}} = \dfrac{14 - 6}{14 + 6}\)",
    r"\(= \dfrac{8}{20} = 0.4\)"))

q(20, "Kinetic Theory",
  p(r"At 300 K, the rms speed of oxygen molecules is \(\sqrt{\dfrac{a + 5}{a}}\) times to that of its average speed in the gas. Then, the value of a will be (used \(\pi = \dfrac{22}{7}\))"),
  opts("27", "24", "32", "28"),
  ["D"],
  p(r"\(V_{rms} = \sqrt{\dfrac{3RT}{m_0}},\ \ V_{avg} = \sqrt{\dfrac{8}{\pi}\cdot\dfrac{RT}{m_0}}\)",
    r"given \(V_{rms} = \sqrt{\dfrac{a + 5}{a}}\,V_{avg}\)",
    r"\(\sqrt{\dfrac{3RT}{m_0}} = \sqrt{\dfrac{a + 5}{a}} \times \sqrt{\dfrac{8}{\pi}\cdot\dfrac{RT}{m_0}}\)",
    r"\(3 = \dfrac{a + 5}{a}\cdot\dfrac{8}{\pi}\)",
    r"\(3 = \dfrac{a + 5}{a}\cdot\dfrac{8}{\frac{22}{7}}\)",
    r"\(3 = \dfrac{a + 5}{a} \times \dfrac{4 \times 7}{11}\)",
    r"\(3 = \dfrac{28(a + 5)}{11a}\)",
    r"\(33a = 28a + 140\)",
    r"\(a = 28\)"))

at(9)

q(21, "System of Particles and Rotational Motion",
  p(r"A particle of mass 100 g is projected at time t = 0 with a speed 20 ms<sup>-1</sup> at an angle \(45^\circ\) to the horizontal as given in the figure. The magnitude of the angular momentum of the particle about the starting point at time t = 2s us found to be \(\sqrt{K}\) kg m<sup>2</sup>/s. The value of K is __________. (Take g = 10 ms<sup>-2</sup>)",
    img(21, 9, (440, 555, 730, 720), "projectile launched from the origin at 45 degrees to the horizontal x-axis, following a dashed parabolic path")),
  [],
  {"value": 800, "tolerance": 0},
  p(r"Torque of \(mg\) at time \(t\) \(= (u_x)\,mg \times t\)",
    r"\(= \dfrac{20}{\sqrt{2}} \times 0.1 \times 10t = \dfrac{20}{\sqrt{2}}\,t\)",
    r"\(L = \int \tau\,dt = \dfrac{20}{\sqrt{2}} \cdot \dfrac{t^2}{2}\Big|_{t=2} = \dfrac{40}{\sqrt{2}} = \sqrt{K}\)",
    r"\(K = \dfrac{1600}{2} = 800\)"),
  note="The printed working writes L = integral of tau dt = 20/sqrt(2) = sqrt(K); the integral over 0 to 2 s is 40/sqrt(2), which is what gives K = 1600/2 = 800. Typed with the integration step shown.")

q(22, "Alternating Current",
  p(r"An inductor of inductance 2 \(\mu\)H is connected in series with a resistance, a variable capacitor and an AC source of frequency 7 kHz. the value of capacitance for which maximum current is drawn into the circuit is \(\dfrac{1}{x}\) F, where the value of x is _______. (Take \(\pi = \dfrac{22}{7}\))"),
  [],
  {"value": 3872, "tolerance": 0},
  p(r"\(X_L = X_C\)",
    r"\(f = \dfrac{1}{2\pi\sqrt{LC}}\)",
    r"\(LC = \dfrac{1}{4\pi^2 f^2}\)",
    r"\(C = \dfrac{1}{4\pi^2 f^2 L} = \dfrac{1}{x}\)",
    r"\(x = 4\pi^2 f^2 L\)",
    r"\(= 4 \times \pi^2 \times 49 \times 10^6 \times 2 \times 10^{-6} = 392\pi^2 = 392 \times \dfrac{22 \times 22}{49} = 3872\)"))

at(10)

q(23, "Current Electricity",
  p(r"A null point is found at 200 cm in potentiometer when cell in secondary circuit is shunted by 5 \(\Omega\). When a resistance of 15 \(\Omega\) is used for shunting, null point moves to 300 cm. the internal resistance of the cell is __\(\Omega\)."),
  [],
  {"value": 5, "tolerance": 0},
  p(r"\(r = \left[\dfrac{\ell_1}{200} - 1\right]5 = \left[\dfrac{\ell_1}{300} - 1\right]15\)",
    r"\(\ell_1 = 400\)",
    r"\(r = \left(\dfrac{400}{200} - 1\right)5 = 5\ \Omega\)"))

q(24, "Experimental Skills",
  p(r"In an experiment of measuring the refractive index of a glass slab using travelling microscope in physics lab, a student measures real thickness of the glass slab as 5.25 mm and apparent thickness of the glass slab as 5.00 mm. Travelling microscope has 20 divisions in one cm on main scale and 50 divisions on vernier scale is equal to 49 divisions on main scale. The estimated uncertainty in the measurement of refractive index of the slab is \(\dfrac{x}{10} \times 10^{-3}\), where is x ______"),
  [],
  {"value": 41, "tolerance": 0},
  p(r"20 MSD = 10 mm",
    r"1 MSD = 0.5 mm",
    r"50 VSD = 49 MSD",
    r"1 VSD \(= \dfrac{49}{50} \times 0.5\) mm",
    r"LC = 1 MSD \(-\) 1 VSD",
    r"LC \(= 0.5\ \mathrm{mm} - \dfrac{49}{50} \times 0.5\ \mathrm{mm} = 0.01\ \mathrm{mm} = \Delta h\)",
    r"\(n = \dfrac{h_{actual}}{h_{apparent}} = \dfrac{5.25}{5} = 1.05\)",
    r"\(\left(\dfrac{dn}{n}\right)_{max} = \dfrac{dh_{actual}}{h_{actual}} + \dfrac{dh_{apparent}}{h_{apparent}} = \dfrac{0.01}{5.25} + \dfrac{0.01}{5}\)",
    r"\(\dfrac{\Delta n_{max}}{1.05} = 0.01 \times \left(\dfrac{1}{5.25} + \dfrac{1}{5}\right) = \dfrac{41}{10} \times 10^{-3}\)",
    r"\(x = 41\)"))

at(11)

q(25, "Motion in a Plane",
  p(r"A car is moving on a circular path of radius 600 m such that the magnitudes of the tangential acceleration and centripetal acceleration are equal. The time taken by the car to completer first quarter of revolution, if it is moving with an initial speed of 54 km/hr is \(t\left(1 - e^{-\pi/2}\right)\)s. The value of t is____."),
  [],
  {"value": 40, "tolerance": 0},
  p(r"\(|a_c| = |a_t|\)",
    r"\(\dfrac{v^2}{R} = \dfrac{dv}{dt}\)",
    r"\(\displaystyle\int_{v_0}^{v}\dfrac{dv}{v^2} = \dfrac{1}{R}\int_0^t dt\)",
    r"\(\dfrac{1}{v_0} - \dfrac{1}{v} = \dfrac{t}{R}\)",
    r"\(\dfrac{1}{v} = \dfrac{1}{v_0} - \dfrac{t}{R}\ \Rightarrow\ v = \dfrac{v_0 R}{R - v_0 t}\)",
    r"\(\dfrac{ds}{dt} = \dfrac{v_0 R}{R - v_0 t}\)",
    r"\(\displaystyle\int_0^{\pi R/2} dS = v_0 R\int_0^t \dfrac{dt}{R - v_0 t}\)",
    r"\(\dfrac{\pi R}{2} = \dfrac{v_0 R}{-v_0}\ln\left(\dfrac{R - v_0 t}{R - 0}\right)\)",
    r"\(\dfrac{\pi}{2} = \ln\left(\dfrac{R}{R - v_0 t}\right)\)",
    r"\(\dfrac{R}{R - v_0 t} = e^{\pi/2} \Rightarrow Re^{-\pi/2} = R - v_0 t\)",
    r"\(t = \dfrac{R}{v_0}\left(1 - e^{-\frac{\pi}{2}}\right) = \dfrac{600}{15} \times \left(1 - e^{-\pi/2}\right) = 40 \times \left(1 - e^{-\pi/2}\right)\)"))

q(26, "Oscillations",
  p(r"A particle of mass 250 g executes a simple harmonic motion under a periodic force F = (-25x) N. The particle attains a maximum speed of 4 m/s during its oscillation. The amplitude of the motion is _____cm."),
  [],
  {"value": 40, "tolerance": 0},
  p(r"\(K = 25,\ \ \omega = \sqrt{\dfrac{25}{0.25}} = 10\) rad/sec",
    r"\(V_{max} = A\omega\)",
    r"\(4 = A \times 10\)",
    r"\(A = 0.4\ \mathrm{m} = 40\ \mathrm{cm}\)"))

q(27, "Electric Charges and Fields",
  p(r"For a charged spherical ball, electrostatic potential inside the ball varies with r as \(V = 2ar^2 + b\). Here, a and b are constant and r is the distance from the centre. The volume charge density inside the ball is \(-\lambda a\epsilon\). The value of \(\lambda\) is ______. \(\epsilon\) = permittivity of the medium"),
  [],
  {"value": 12, "tolerance": 0},
  p(r"\(E = -\dfrac{dU}{dr} = 4ar\)",
    r"\(E \cdot 4\pi r^2 = \dfrac{q_{in}}{\epsilon_0}\)",
    r"\(\dfrac{3\epsilon_0 \times E}{r} = \rho\)",
    r"\(\dfrac{3\epsilon_0 \times 4ar}{r} = 12\epsilon_0 a\)"),
  note="The working takes E = -dU/dr = 4ar, dropping the sign (E = -4ar r-hat); with the sign, rho = -12 epsilon a = -lambda a epsilon, so lambda = 12 as keyed.")

at(12)

q(28, "Mechanical Properties of Fluids",
  p(r"A metal block of base are 0.20 m<sup>2</sup> is placed on a table, as shown in figure. A liquid film of thickness 0.25 mm is inserted between the block and the table. The block is pushed by a horizontal force of 0.1 N and moves with a constant speed. If the viscosity of the liquid is \(5.0 \times 10^{-3}\) Pl, the speed of block is______\(\times 10^{-3}\) m/s",
    img(28, 12, (435, 475, 760, 620), "metal block on a table with a thin liquid film between them, pushed to the right by a horizontal force of 0.1 N")),
  [],
  {"value": 25, "tolerance": 0},
  p(r"\(V = \dfrac{F D}{A\eta} = 25 \times 10^{-3}\ \mathrm{m/sec}\)"))

q(29, "Wave Optics",
  p(r"Unpolarised light is incident on the boundary between two dielectric media whose dielectric constants are 2.8 (medium-1) and 6.8 (medium-2), respectively. To satisfy the condition, so that the reflected by refracted rays are perpendicular to each other, the angle of incidence should be \(\tan^{-1}\left(1 + \dfrac{10}{\theta}\right)^{\frac{1}{2}}\) the value of \(\theta\) is______. (Given for dielectric media, \(\mu_r = 1\))"),
  [],
  {"value": 7, "tolerance": 0},
  p(r"\(\sqrt{\dfrac{6.8}{2.8}} = \tan\left(1 + \dfrac{10}{\theta}\right)^{\frac{1}{2}}\)",
    r"\(\dfrac{68}{28} = 1 + \dfrac{10}{\theta}\ \Rightarrow\ \theta = \dfrac{28}{4} = 7\)"))

q(30, "Current Electricity",
  p(r"When two resistance R<sub>1</sub> and R<sub>2</sub> connected in series and introduced into the left gap of a meter bridge and a resistance of 10 \(\Omega\) is introduced into the right gap, a null point is found at 60 cm from left side. When R<sub>1</sub> and R<sub>2</sub> are connected in parallel and introduced into the left gap, a resistance of 3 \(\Omega\) is introduced into the right-gap to get null point at 40 cm from left end. The product of R<sub>1</sub> R<sub>2</sub> is _____\(\Omega^2\)"),
  [],
  {"value": 30, "tolerance": 0},
  p(r"\(\dfrac{R_1 + R_2}{10} = \dfrac{60}{40}\ ;\)",
    r"\(\dfrac{\dfrac{R_1 \times R_2}{R_1 + R_2}}{3} = \dfrac{40}{60}\)",
    r"\(\dfrac{R_1 R_2}{3(R_1 + R_2)} = \dfrac{10}{R_1 + R_2}\ \Rightarrow\ R_1 R_2 = 30\)"))

paper.save()
