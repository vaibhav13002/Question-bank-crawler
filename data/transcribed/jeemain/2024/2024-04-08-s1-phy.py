"""8 Apr 2024 Shift 1, Physics (Q1-Q30), from Career Point's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2024-04-08-s1-phy")
q, img, at = paper.q, paper.img, paper.at

at(1)

q(1, "Laws of Motion",
  p(r"Three bodies A, B and C have equal kinetic energies and their masses are 400 g, 1.2 kg and 1.6 kg respectively. The ratio of their linear momenta is :"),
  opts(r"\(1 : \sqrt{3} : 2\)", r"\(1 : \sqrt{3} : \sqrt{2}\)", r"\(\sqrt{2} : \sqrt{3} : 1\)", r"\(\sqrt{3} : \sqrt{2} : 1\)"),
  ["A"],
  p(r"\(KE = \frac{p^2}{2m}\)",
    r"\(P \propto \sqrt{m}\)",
    r"Hence, \(P_A : P_B : P_C\)",
    r"\(= \sqrt{400} : \sqrt{1200} : \sqrt{1600} = 1 : \sqrt{3} : 2\)"))

q(2, "Electromagnetic Waves",
  p(r"Average force exerted on a non-reflecting surface at normal incidence is \(2.4 \times 10^{-4}\) N. If 360 W/cm\(^2\) is the light energy flux during span of 1 hour 30 minutes. Then the area of the surface is :"),
  opts(r"0.2 m\(^2\)", r"0.02 m\(^2\)", r"20 m\(^2\)", r"0.1 m\(^2\)"),
  ["B"],
  p(r"Pressure \(= \frac{I}{C} = \frac{F}{A}\)",
    r"\(\Rightarrow \frac{360}{10^{-4} \times 3 \times 10^8} = \frac{2.4 \times 10^{-4}}{A}\)",
    r"\(\Rightarrow A = 2 \times 10^{-2}\ \text{m}^2 = 0.02\ \text{m}^2\)"))

q(3, "Dual Nature of Radiation and Matter",
  p(r"A proton and an electron are associated with same de-Broglie wavelength. The ratio of their kinetic energies is: (Assume \(h = 6.63 \times 10^{-34}\) J s, \(m_e = 9.0 \times 10^{-31}\) kg and \(m_p = 1836\) times \(m_e\))"),
  opts("1 : 1836", r"\(1 : \frac{1}{1836}\)", r"\(1 : \frac{1}{\sqrt{1836}}\)", r"\(1 : \sqrt{1836}\)"),
  ["A"],
  p(r"\(\lambda\) is same for both",
    r"\(P = \frac{h}{\lambda}\) same for both",
    r"\(P = \sqrt{2mK}\)",
    "Hence,",
    r"\(K \propto \frac{1}{m}\)",
    r"\(\Rightarrow \frac{KE_p}{KE_e} = \frac{m_e}{m_p} = \frac{1}{1836}\)"))

at(2)

q(4, "Kinetic Theory",
  p(r"A mixture of one mole of monoatomic gas and one mole of a diatomic gas (rigid) are kept at room temperature (\(27^\circ\)C). The ratio of specific heat of gases at constant volume respectively is:"),
  opts(r"\(\frac{7}{5}\)", r"\(\frac{3}{2}\)", r"\(\frac{3}{5}\)", r"\(\frac{5}{3}\)"),
  ["C"],
  p(r"\(\frac{(C_v)_{mono}}{(C_v)_{dia}} = \frac{\frac{3}{2}R}{\frac{5}{2}R} = \frac{3}{5}\)"))

q(5, "Units and Measurement",
  p(r"In an expression \(a \times 10^b\)"),
  opts(r"a is order of magnitude for \(b \le 5\)", r"b is order of magnitude for \(a \le 5\)",
       r"b is order of magnitude for \(5 \lt a \le 10\)", r"b is order of magnitude for \(a \ge 5\)"),
  ["B"],
  p(r"\(a \times 10^b\)",
    r"if \(a \le 5\) order is b",
    r"\(a \gt 5\) order is \(b + 1\)"))

q(6, "Current Electricity",
  p("In the given circuit, the terminal potential difference of the cell is :",
    img(6, 2, (478, 555, 745, 665), "a cell of emf 3 V with internal resistance 1 ohm (in a dashed box) connected across two 4 ohm resistors in parallel")),
  opts("2 V", "4 V", "1.5 V", "3 V"),
  ["A"],
  p(img(6, 2, (185, 730, 420, 922), "the circuit reduced step by step: the two 4 ohm resistors in parallel are replaced by one 2 ohm resistor across the 3 V cell with 1 ohm internal resistance"),
    r"\(i = \frac{3}{1 + 2} = 1\ \text{A}\)",
    r"\(v = E - ir = 3 - 1 \times 1 = 2\ \text{V}\)"))

q(7, "Nuclei",
  p(r"Binding energy of a certain nucleus is \(18 \times 10^8\) J. How much is the difference between total mass of all the nucleons and nuclear mass of the given nucleus:"),
  opts(r"0.2 \(\mu\)g", r"20 \(\mu\)g", r"2 \(\mu\)g", r"10 \(\mu\)g"),
  ["B"],
  p(r"\(\Delta mc^2 = 18 \times 10^8\)",
    r"\(\Delta m \times 9 \times 10^{16} = 18 \times 10^8\)",
    r"\(\Delta m = 2 \times 10^{-8}\ \text{kg} = 20\ \mu\text{g}\)"))

q(8, "Magnetism and Matter",
  p("Paramagnetic substances:",
    "A. align themselves along the directions of external magnetic field.",
    "B. attract strongly towards external magnetic field.",
    "C. has susceptibility little more than zero.",
    "D. move from a region of strong magnetic field to weak magnetic field.",
    "Choose the <b>most appropriate</b> answer from the options given below:"),
  opts("A, B, C, D", "B, D Only", "A, B, C Only", "A, C Only"),
  ["D"],
  p("A, C only"))

at(3)

q(9, "Motion in a Plane",
  p(r"A clock has 75 cm, 60 cm long second hand and minute hand respectively. In 30 minutes duration the tip of second hand will travel x distance more than the tip of minute hand. The value of x in meter is nearly (Take \(\pi\) = 3.14) :"),
  opts("139.4", "140.5", "220.0", "118.9"),
  ["A"],
  p(r"\(x_{min} = \pi \times r_{min} = \pi \times \frac{60}{100}\) m.",
    r"\(x_{second} = 30 \times 2\pi \times r_{second}\)",
    r"\(= 30 \times 2\pi \times \frac{75}{100}\)",
    r"\(x = x_{second} - x_{min} = 139.4\) m"))

q(10, "Units and Measurement",
  p(r"Young's modulus is determined by the equation given by \(Y = 49000\ \frac{m}{\ell}\ \frac{\text{dyne}}{\text{cm}^2}\) where M is the mass and \(\ell\) is the extension of wire used in the experiment. Now error in Young modules (Y) is estimated by taking data from M-\(\ell\) plot in graph paper. The smallest scale divisions are 5 g and 0.02 cm along load axis and extension axis respectively. If the value of M and \(\ell\) are 500 g and 2 cm respectively then percentage error of Y is :"),
  opts(r"0.2 %", r"0.02 %", r"2 %", r"0.5 %"),
  ["C"],
  p(r"\(\frac{\Delta Y}{Y} = \frac{\Delta m}{m} + \frac{\Delta \ell}{\ell}\)",
    r"\(= \frac{5}{500} + \frac{0.02}{2} = 0.01 + 0.01\)",
    r"\(\frac{\Delta Y}{Y} = 0.02 \Rightarrow \%\ \frac{\Delta Y}{Y} = 2\%\)"))

q(11, "Thermodynamics",
  p(r"Two different adiabatic paths for the same gas intersect two isothermal curves as shown in P-V diagram. The relation between the ratio \(\frac{V_a}{V_d}\) and the ratio \(\frac{V_b}{V_c}\) is :",
    img(11, 3, (470, 895, 750, 1145), "P-V diagram with two isothermal curves and two adiabatic curves crossing them at points a, b, c and d; the volumes of the points are marked on the V axis as V_a, V_d, V_b, V_c from left to right")),
  opts(r"\(\frac{V_a}{V_d} = \left(\frac{V_b}{V_c}\right)^{-1}\)", r"\(\frac{V_a}{V_d} \ne \frac{V_b}{V_c}\)",
       r"\(\frac{V_a}{V_d} = \frac{V_b}{V_c}\)", r"\(\frac{V_a}{V_d} = \left(\frac{V_b}{V_c}\right)^{2}\)"),
  ["C"],
  p("For adiabatic process",
    r"\(TV^{\gamma - 1} = \text{constant}\)",
    r"\(T_a \cdot V_a^{\gamma - 1} = T_d \cdot V_d^{\gamma - 1}\)",
    r"\(\left(\frac{V_a}{V_d}\right)^{\gamma - 1} = \frac{T_d}{T_a}\)",
    r"\(T_b \cdot V_b^{\gamma - 1} = T_c \cdot V_c^{\gamma - 1}\)",
    r"\(\left(\frac{V_b}{V_c}\right)^{\gamma - 1} = \frac{T_c}{T_b}\)",
    r"\(\frac{V_a}{V_d} = \frac{V_b}{V_c}\)  \(\left(\because T_d = T_c,\ T_a = T_b\right)\)"))

at(4)

q(12, "Gravitation",
  p(r"Two planets A and B having masses \(m_1\) and \(m_2\) move around the sun in circular orbits of \(r_1\) and \(r_2\) radii respectively. If angular momentum of A is L and that of B is 3L, the ratio of time period \(\left(\frac{T_A}{T_B}\right)\) is :"),
  opts(r"\(\left(\frac{r_2}{r_1}\right)^{3/2}\)", r"\(\left(\frac{r_1}{r_2}\right)^{3}\)",
       r"\(\frac{1}{27}\left(\frac{m_2}{m_1}\right)^{3}\)", r"\(27\left(\frac{m_1}{m_2}\right)^{3}\)"),
  ["C"],
  p(r"\(\frac{\pi r_1^2}{T_A} = \frac{L}{2m_1}\)  \(\ldots\)(1)",
    r"\(\frac{\pi r_2^2}{T_B} = \frac{3L}{2m_2}\)  \(\ldots\)(2)",
    r"\(\Rightarrow \frac{T_A}{T_B} = 3 \cdot \frac{m_1}{m_2} \cdot \left(\frac{r_1}{r_2}\right)^2\)",
    r"\(\left(\frac{T_A}{T_B}\right)^2 = \left(\frac{r_1}{r_2}\right)^3 \Rightarrow \left(\frac{r_1}{r_2}\right)^2 = \left(\frac{T_A}{T_B}\right)^{4/3}\)",
    r"\(\Rightarrow \frac{1}{27}\cdot\left(\frac{m_2}{m_1}\right)^3 = \left(\frac{T_A}{T_B}\right)\)"))

q(13, "Alternating Current",
  p("A LCR circuit is at resonance for a capacitor C, inductance L and resistance R. Now the value of resistance is halved keeping all other parameters same. The current amplitude at resonance will be now:"),
  opts("Zero", "double", "same", "halved"),
  ["B"],
  p(r"In resonance \(Z = R\)",
    r"\(I = \frac{V}{R}\)",
    r"\(R \rightarrow\) halved",
    r"\(\Rightarrow I \rightarrow 2I\)",
    "I becomes doubled."))

q(14, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p("The output Y of following circuit for given inputs is :",
    img(14, 4, (438, 1210, 790, 1340), "logic circuit with inputs A and B: A and the NOT of B feed an OR gate; B and the NOT of A feed an AND gate; the outputs of the OR gate and the AND gate feed a final AND gate whose output is Y")),
  opts(r"\(A \bullet B(A + B)\)", r"\(A \bullet B\)", "0", r"\(\bar{A} \bullet B\)"),
  ["C"],
  p("By truth table",
    "<table><tr><th>A</th><th>B</th><th>Y</th></tr>"
    "<tr><td>0</td><td>0</td><td>0</td></tr>"
    "<tr><td>0</td><td>1</td><td>0</td></tr>"
    "<tr><td>1</td><td>0</td><td>0</td></tr>"
    "<tr><td>1</td><td>1</td><td>0</td></tr></table>"))

at(5)

q(15, "Electrostatic Potential and Capacitance",
  p("Two charged conducting spheres of radii a and b are connected to each other by a conducting wire. The ratio of charges of the two spheres respectively is:"),
  opts(r"\(\sqrt{ab}\)", "ab", r"\(\frac{a}{b}\)", r"\(\frac{b}{a}\)"),
  ["C"],
  p("Potential at surface will be same",
    r"\(\frac{Kq_1}{a} = \frac{Kq_2}{b}\)",
    r"\(\frac{q_1}{q_2} = \frac{a}{b}\)"))

q(16, "Mechanical Properties of Fluids",
  p("Correct Bernoulli's equation is (symbols have their usual meaning) :"),
  opts(r"\(P + mgh + \frac{1}{2}mv^2 = \text{constant}\)", r"\(P + \rho gh + \frac{1}{2}\rho v^2 = \text{constant}\)",
       r"\(P + \rho gh + \rho v^2 = \text{constant}\)", r"\(P + \frac{1}{2}\rho gh + \frac{1}{2}\rho v^2 = \text{constant}\)"),
  ["B"],
  p(r"\(P + \rho gh + \frac{1}{2}\rho v^2 = \text{constant}\)"))

q(17, "Laws of Motion",
  p("A player caught a cricket ball of mass 150 g moving at a speed of 20 m/s. If the catching process is completed in 0.1 s, the magnitude of force exerted by the ball on the hand of the player is :"),
  opts("150 N", "3 N", "30 N", "300 N"),
  ["C"],
  p(r"\(F = \frac{\Delta P}{\Delta t} = \frac{mv - 0}{0.1} = \frac{150 \times 10^{-3} \times 20}{0.1} = 30\ \text{N}\)"))

q(18, "Laws of Motion",
  p(r"A stationary particle breaks into two parts of masses \(m_A\) and \(m_B\) which move with velocities \(v_A\) and \(v_B\) respectively. The ratio of their kinetic energies (\(K_B : K_A\)) is :"),
  opts(r"\(v_B : v_A\)", r"\(m_B : m_A\)", r"\(m_Bv_B : m_Av_A\)", "1 : 1"),
  ["A"],
  p("Initial momentum is zero.",
    r"Hence \(|P_A| = |P_B|\)",
    r"\(\Rightarrow m_Av_A = m_Bv_B\)",
    r"\(\frac{(KE)_A}{(KE)_B} = \frac{\frac{1}{2}m_Av_A^2}{\frac{1}{2}m_Bv_B^2} = \frac{v_A}{v_B}\)",
    r"\(\frac{(KE)_B}{(KE)_A} = \frac{v_B}{v_A}\)"))

at(6)

q(19, "Ray Optics and Optical Instruments",
  p(r"Critical angle of incidence for a pair of optical media is \(45^\circ\). The refractive indices of first and second media are in the ratio:"),
  opts(r"\(\sqrt{2} : 1\)", "1 : 2", r"\(1 : \sqrt{2}\)", "2 : 1"),
  ["A"],
  p(r"\(\sin\theta_c = \frac{\mu_R}{\mu_d} = \frac{\mu_2}{\mu_1}\)",
    r"\(\sin 45^\circ = \frac{\mu_2}{\mu_1}\)",
    r"\(\Rightarrow \frac{1}{\sqrt{2}} = \frac{\mu_2}{\mu_1}\)",
    r"\(\Rightarrow \frac{\mu_1}{\mu_2} = \frac{\sqrt{2}}{1}\)"))

q(20, "Experimental Skills",
  p(r"The diameter of a sphere is measured using a vernier caliper whose 9 divisions of main scale are equal to 10 divisions of vernier scale. The shortest division on the main scale is equal to 1 mm. The main scale reading is 2 cm and second division of vernier scale coincides with a division on main scale. If mass of the sphere is 8.635 g, the density of the sphere is:"),
  opts(r"2.5 g/cm\(^3\)", r"1.7 g/cm\(^3\)", r"2.2 g/cm\(^3\)", r"2.0 g/cm\(^3\)"),
  ["D"],
  p(r"Given 9MSD = 10VSD",
    "mass = 8.635 g",
    r"LC = 1 MSD \(-\) 1 VSD",
    r"LC = 1 MSD \(-\ \frac{9}{10}\) MSD",
    r"LC = \(\frac{1}{10}\) MSD",
    "LC = 0.01 cm",
    r"Reading of diameter = MSR + LC \(\times\) VSR",
    r"\(= 2\ \text{cm} + (0.01) \times (2) = 2.02\ \text{cm}\)",
    r"Volume of sphere \(= \frac{4}{3}\pi\left(\frac{d}{2}\right)^3 = \frac{4}{3}\pi\left(\frac{2.02}{2}\right)^3 = 4.32\ \text{cm}^3\)",
    r"Density \(= \frac{\text{mass}}{\text{volume}} = \frac{8.635}{4.32} = 1.998 \sim 2.00\) g/cm\(^3\)"),)

q(21, "System of Particles and Rotational Motion",
  p(r"A uniform thin metal plate of mass 10 kg with dimensions is shown. The ratio of x and y coordinates of center of mass of plate is \(\frac{n}{9}\) value of n is_______.",
    img(21, 6, (440, 1135, 785, 1375), "uniform thin plate with corners at (0,0), (3,0), (3,2) and (0,2) and a rectangular notch removed from the top edge: the notch has corners (1,2), (1,1), (2,1) and (2,2)")),
  [],
  {"value": 15, "tolerance": 0},
  p(r"\(m_1 = \sigma \times 5 = 10\) Kg",
    r"\(m_2 = \sigma \times 1 = 2\) Kg",
    r"\(m_3 = \sigma \times 6 = 12\) Kg",
    img(21, 7, (185, 135, 625, 512), "the plate is treated as the full rectangle (mass m3 = 12 kg, centre of mass at the middle) made up of the notched plate (m1 = 10 kg, centre of mass (x1, y1)) plus the removed square piece (m2 = 2 kg, with its own centre of mass)"),
    r"\(\Rightarrow m_1x_1 + m_2x_2 = m_3x_3\)",
    r"\(10x_1 + 2(1.5) = 12(1.5) \Rightarrow x_1 = 1.5\) cm",
    r"\(\Rightarrow m_1y_1 + m_2y_2 = m_3y_3\)",
    r"\(10y_1 + 2(1.5) = 12 \times 1 \Rightarrow y_1 = 0.9\) cm",
    r"\(\frac{x_1}{y_1} = \frac{1.5}{0.9} = \frac{15}{9}\)",
    "n = 15"))

at(7)

q(22, "Moving Charges and Magnetism",
  p(r"An electron with kinetic energy 5 eV enters a region of uniform magnetic field of 3 \(\mu\)T perpendicular to its direction. An electric field E is applied perpendicular to the direction of velocity and magnetic field. The value of E, so that electron moves along the same path, is_______ NC\(^{-1}\). (Given, mass of electron = \(9 \times 10^{-31}\) kg, electric charge = \(1.6 \times 10^{-19}\) C)"),
  [],
  {"value": 4, "tolerance": 0},
  p("For the given condition of moving undeflected, net force should be zero.",
    r"\(qE = qVB\)",
    r"\(E = VB\)",
    r"\(= \sqrt{\frac{2 \times KE}{m}} \times B\)",
    r"\(= \sqrt{\frac{2 \times 5 \times 1.6 \times 10^{-19}}{9 \times 10^{-31}}} \times 3 \times 10^{-6} = 4\) N/C"))

q(23, "Electromagnetic Induction",
  p(r"A square loop PQRS having 10 turns, area \(3.6 \times 10^{-3}\) m\(^2\) and resistance 100 \(\Omega\) is slowly and uniformly being pulled out of a uniform magnetic field of magnitude B = 0.5 T as shown. Work done in pulling the loop out of the field in 1.0 s is _________ \(\times 10^{-6}\) J.",
    img(23, 7, (480, 1170, 750, 1385), "square loop PQRS with P and Q at the top, S and R at the bottom, being pulled to the left with velocity v out of a uniform magnetic field directed into the page (crosses)")),
  [],
  {"value": 3, "tolerance": 0},
  p(r"\(e = NB\ell v\)",
    r"\(i = \frac{e}{R} = \frac{NB\ell v}{R}\)",
    r"\(F = N(i\ell B) = \frac{N^2B^2\ell^2 v}{R}\)",
    r"\(W = F \times \ell = \frac{N^2B^2\ell^3}{R}\left(\frac{\ell}{t}\right)\)",
    r"\(A = \ell^2\)",
    r"\(W = \frac{(10 \times 10)(0.5)^2 \times (3.6 \times 10^{-3})^2}{100 \times 1}\)",
    r"\(W = 3.24 \times 10^{-6}\) J"))

at(8)

q(24, "Current Electricity",
  p(r"Resistance of a wire at \(0^\circ\)C, \(100^\circ\)C and \(t^\circ\)C is found to be 10 \(\Omega\), 10.2 \(\Omega\) and 10.95 \(\Omega\) respectively. The temperature t in Kelvin scale is______."),
  [],
  {"value": 748, "tolerance": 0},
  p(r"\(R = R_0(1 + \alpha\Delta T)\)",
    r"\(\frac{\Delta R}{R_0} = \alpha\Delta T\)",
    "<b>Case-I</b>",
    r"\(0^\circ C \rightarrow 100^\circ C\)",
    r"\(\frac{10.2 - 10}{10} = \alpha(100 - 0)\)  \(\ldots\)(1)",
    "<b>Case-II</b>",
    r"\(0^\circ C \rightarrow t^\circ C\)",
    r"\(\frac{10.95 - 10}{10} = \alpha(t - 0)\)  \(\ldots\)(2)",
    r"\(\Rightarrow \frac{t}{100} = \frac{0.95}{0.2} = 475^\circ\)C",
    r"\(t = 475 + 273 = 748\) K"))

q(25, "Electric Charges and Fields",
  p(r"An electric field, \(\vec{E} = \frac{2\hat{i} + 6\hat{j} + 8\hat{k}}{\sqrt{6}}\) passes through the surface of 4 m\(^2\) area having unit vector \(\hat{n} = \left(\frac{2\hat{i} + \hat{j} + \hat{k}}{\sqrt{6}}\right)\). The electric flux for that surface is _______ V-m."),
  [],
  {"value": 12, "tolerance": 0},
  p(r"\(\phi = \vec{E} \cdot \vec{A}\)",
    r"\(= \left(\frac{2\hat{i} + 6\hat{j} + 8\hat{k}}{\sqrt{6}}\right) \cdot 4\left(\frac{2\hat{i} + \hat{j} + \hat{k}}{\sqrt{6}}\right)\)",
    r"\(= \frac{4}{6} \times (4 + 6 + 8) = 12\) Vm"))

q(26, "Mechanical Properties of Fluids",
  p(r"A liquid column of height 0.04 cm balances excess pressure of soap bubble of certain radius. If density of liquid is \(8 \times 10^3\) kg m\(^{-3}\) and surface tension of soap solution is 0.28 Nm\(^{-1}\), then diameter of the soap bubble is________ cm. (if g = 10 ms\(^{-2}\))"),
  [],
  {"value": 7, "tolerance": 0},
  p(r"\(\rho gh = \frac{4S}{R}\)",
    r"\(\Rightarrow R = \frac{4 \times 0.28}{8 \times 10^3 \times 10 \times 4 \times 10^{-4}}\)",
    r"\(\Rightarrow \frac{0.28}{8}\) m \(= \frac{28}{8}\) cm",
    r"\(\Rightarrow R = 3.5\) cm",
    "Diameter = 7 cm"))

at(9)

q(27, "Waves",
  p(r"A closed and an open organ pipe have same lengths. If the ratio of frequencies of their seventh overtones is \(\left(\frac{a - 1}{a}\right)\) then the value of a is ________."),
  [],
  {"value": 16, "tolerance": 0},
  p("For closed organ pipe",
    r"\(f_c = (2n + 1)\frac{v}{4\ell} = \frac{15v}{4\ell}\)",
    "For open organ pipe",
    r"\(f_o = (n + 1)\frac{v}{2\ell} = \frac{8v}{2\ell}\)",
    r"\(\frac{f_c}{f_o} = \frac{15}{16} = \frac{a - 1}{a}\)",
    r"\(\Rightarrow a = 16\)"))

q(28, "Motion in a Plane",
  p(r"Three vectors \(\overrightarrow{OP}\), \(\overrightarrow{OQ}\) and \(\overrightarrow{OR}\) each of magnitude A are acting as shown in figure. The resultant of the three vectors is \(A\sqrt{x}\). The value of x is _____.",
    img(28, 9, (520, 800, 710, 990), "a circle with centre O; vector OP points right to P, vector OQ points up to Q (90 degrees from OP), and vector OR points down and to the right to R, 45 degrees below OP")),
  [],
  {"value": 3, "tolerance": 0},
  p(img(28, 9, (190, 1038, 470, 1232), "the three vectors resolved: A along +x, A along +y, and the third vector's components A/sqrt(2) along +x and A/sqrt(2) along -y"),
    r"\(\vec{R} = \left(A + \frac{A}{\sqrt{2}}\right)\hat{i} + \left(A - \frac{A}{\sqrt{2}}\right)\hat{j}\)",
    r"\(|\vec{R}| = \sqrt{\left(A + \frac{A}{\sqrt{2}}\right)^2 + \left(A - \frac{A}{\sqrt{2}}\right)^2} = \sqrt{3}\,A\)"))

at(10)

q(29, "Wave Optics",
  p(r"A parallel beam of monochromatic light of wavelength 600 nm passes through single slit of 0.4 mm width. Angular divergence corresponding to second order minima would be _____\(\times 10^{-3}\) rad."),
  [],
  {"value": 6, "tolerance": 0},
  p(r"\(\sin\theta \approx \theta \approx \frac{2\lambda}{b}\)",
    r"\(= \frac{2 \times 600 \times 10^{-9}}{4 \times 10^{-4}} = 3 \times 10^{-3}\) rad",
    r"Total divergence \(= (3 + 3) \times 10^{-3} = 6 \times 10^{-3}\) rad"))

q(30, "Atoms",
  p(r"In an alpha particle scattering experiment distance of closest approach for the \(\alpha\) particle is \(4.5 \times 10^{-14}\) m. If target nucleus has atomic number 80, then maximum velocity of \(\alpha\)-particle is ________ \(\times 10^5\) m/s approximately. (\(\frac{1}{4\pi\epsilon_0} = 9 \times 10^9\) SI unit, mass of \(\alpha\) particle = \(6.72 \times 10^{-27}\) kg)"),
  [],
  {"value": 156, "tolerance": 0},
  p(r"\(v = \sqrt{\frac{4KZe^2}{m r_{min}}} = \sqrt{\frac{4 \times 9 \times 10^9 \times 80}{6.72 \times 10^{-27} \times 4.5 \times 10^{-14}}} \times 1.6 \times 10^{-19}\)",
    r"\(= 9.759 \times 10^{25} \times 1.6 \times 10^{-19}\)",
    r"\(= 156 \times 10^5\) m/s"))

paper.save()
