"""24 Jan 2023 Shift 2, Physics (Q1-Q30), from Resonance's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2023-01-24-s2-phy")
q, img, at = paper.q, paper.img, paper.at

at(2)

q(1, "Motion in a Plane",
  p(r"If two vectors \(\vec{P} = \hat{i} + 2m\hat{j} + m\hat{k}\) and \(\vec{Q} = 4\hat{i} + 2\hat{j} + m\hat{k}\) are perpendicular to each other. Then, the value of m will be :"),
  opts(r"\(-1\)", "2", "3", "1"),
  ["B"],
  p(r"\(\vec{P}\cdot\vec{Q} = 0\)",
    r"\(\Rightarrow 4 - 4m + m^2 = 0\)",
    r"\(m = 2\)"),
  status="NEEDS_REVIEW",
  note="The question prints Q = 4i + 2j + mk, which gives (m + 2)^2 = 0, i.e. m = -2 (not an option). The key (option 2) and the working (4 - 4m + m^2 = 0) correspond to Q = 4i - 2j + mk, so a minus sign appears to be missing in the source.")

q(2, "Kinetic Theory",
  p(r"Let \(\gamma_1\) be the ratio of molar specific heat at constant pressure and molar specific heat at constant volume of a monoatomic gas and \(\gamma_2\) be the similar ratio of diatomic gas. Considering the diatomic gas molecule as a rigid rotator, the ratio, \(\frac{\gamma_1}{\gamma_2}\) is :"),
  opts(r"\(\frac{21}{25}\)", r"\(\frac{25}{21}\)", r"\(\frac{35}{27}\)", r"\(\frac{27}{35}\)"),
  ["B"],
  p(r"Degree of freedom for monoatomic = 3, \(\gamma_1 = 1 + \frac{2}{3} = \frac{5}{3}\)",
    r"Degree of freedom for diatomic = 5, \(\gamma_2 = 1 + \frac{2}{5} = \frac{7}{5}\)",
    r"\(\frac{\gamma_1}{\gamma_2} = \frac{5}{3} \times \frac{5}{7} = \frac{25}{21}\)"))

q(3, "Gravitation",
  p("Given below are two statements :",
    "Statement I : Acceleration due to earth's gravity decreases as you go 'up' or 'down' from earth's surface.",
    "Statement II : Acceleration due to earth's gravity is same at a height 'h' and depth 'd' from earth's surface. if h = d.",
    "In the light of above statements, choose the most appropriate answer from the options given below"),
  opts("Statement I is correct but statement II is incorrect.",
       "Both Statement I and Statement II are incorrect",
       "Both Statement I and II are correct.",
       "Statement I is incorrect but statement II is correct"),
  ["A"],
  None)

q(4, "Electrostatic Potential and Capacitance",
  p(r"The electric potential at the centre of two concentric half rings of radii \(R_1\) and \(R_2\), having same linear charge density \(\lambda\) is :",
    img(4, 2, (440, 1085, 740, 1250), "two concentric positively charged half rings with radii R1 (inner) and R2 (outer), centre O")),
  opts(r"\(\frac{2\lambda}{\epsilon_0}\)", r"\(\frac{\lambda}{2\epsilon_0}\)", r"\(\frac{\lambda}{4\epsilon_0}\)", r"\(\frac{\lambda}{\epsilon_0}\)"),
  ["B"],
  p(r"\(V_0 = \frac{\lambda}{4\epsilon_0} + \frac{\lambda}{4\epsilon_0} = \frac{\lambda}{2\epsilon_0}\)"))

at(3)

q(5, "Electromagnetic Waves",
  p("Match List I with List II",
    "List I: A. AM Broadcast; B. FM Broadcast; C. Television; D. Satellite Communication",
    "List II: I. 88–108 MHz; II. 540 – 1600 kHz; III. 3.7 – 4.2 GHz; IV. 54 MHz – 890 MHz",
    "Choose the correct answer from the options given below :"),
  opts("A–II, B–III, C–I, D–IV", "A–II, B–I, C–IV, D–III",
       "A–IV, B–III, C–I, D–II", "A–I, B–III, C–II, D–IV"),
  ["B"],
  None)

q(6, "Laws of Motion",
  p("A body of mass 200 g is tied to a spring of spring constant 12.5 N/m, while the other end of spring is fixed at point O. If the body moves about O in a circular path on a smooth horizontal surface with constant angular speed 5 rad/s. Then the ratio of extension in the spring to its natural length will be :"),
  opts("1 : 1", "2 : 3", "2 : 5", "1 : 2"),
  ["B"],
  p(r"\(kx = m\omega^2(\ell + x)\)",
    r"\(\frac{\ell + x}{x} = \frac{k}{m\omega^2}\)",
    r"\(\frac{\ell}{x} + 1 = \frac{12.5}{0.2 \times 25}\ ;\ \ \frac{\ell}{x} = \frac{1}{0.2 \times 2} - 1\)",
    r"\(\frac{\ell}{x} = \frac{10}{4} - 1 = \frac{6}{4} = \frac{3}{2}\ ;\ \ \frac{\ell}{x} = 1.5\)"))

q(7, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p("The logic gate equivalent to the given circuit diagram is",
    img(7, 3, (440, 765, 800, 1105), "circuit with a +5 V supply, two switches A1 and B1 in parallel feeding a lamp Y (glow, current I) in series with a resistor to earth")),
  opts("NOR", "NAND", "OR", "AND"),
  ["B"],
  p("Output of the circuit: the gate will be a NAND gate.",
    "A = 0, B = 0 gives Y = 1; A = 1, B = 0 gives Y = 1; A = 0, B = 1 gives Y = 1; A = 1, B = 1 gives Y = 0."))

at(4)

q(8, "Ray Optics and Optical Instruments",
  p("When a beam of white light is allowed to pass through convex lens parallel to principal axis, the different colours of light converge at different point on the principle axis after refraction. This is called :"),
  opts("Scattering", "Chromatic aberration", "Spherical aberration", "Polarisation"),
  ["B"],
  None)

q(9, "Atoms",
  p(r"A photon is emitted in transition from n = 4 to n = 1 level in hydrogen atom. The corresponding wavelength for this transition is (given, h = 4 \(\times\) 10<sup>−15</sup> eVs) :"),
  opts("941 nm", "974 nm", "99.3 nm", "94.1 nm"),
  ["D"],
  p(r"\(\frac{hc}{\lambda} = 13.6z^2\left(\frac{1}{n_1^2} - \frac{1}{n_2^2}\right)\)",
    r"\(\frac{4 \times 10^{-15} \times 3 \times 10^8}{\lambda} = 13.6\left(\frac{1}{1^2} - \frac{1}{4^2}\right)\)",
    r"\(\frac{12 \times 10^{-7}}{\lambda} = 13.6 \times \frac{15}{16}\)",
    r"\(\lambda = 94.1\) nm"))

q(10, "Motion in a Straight Line",
  p("The velocity time graph of a body moving in a straight line is shown in figure.",
    img(10, 4, (410, 640, 800, 818), "velocity-time graph: v = 8 m/s for 0 to 2 s, -4 m/s for 2 to 4 s, 4 m/s for 4 to 8 s, -4 m/s for 8 to 10 s"),
    "The ratio of displacement to distance travelled by the body in time 0 to 10s is :"),
  opts("1 : 2", "1 : 4", "1 : 3", "1 : 1"),
  ["C"],
  p(r"\(|\Delta\vec{r}| = 16 - 8 + 16 - 8 = 16\)",
    r"Distance \(= 16 + 8 + 16 + 8 = 48\)",
    r"Ans. \(\frac{1}{3}\)"))

q(11, "Moving Charges and Magnetism",
  p(r"A long solenoid is formed by winding 70 turns cm<sup>−1</sup>. If 2.0 A current flows, then the magnetic field produced inside the solenoid is _______ (\(\mu_0 = 4\pi \times 10^{-7}\) TmA<sup>−1</sup>)"),
  opts(r"\(88 \times 10^{-4}\) T", r"\(1232 \times 10^{-4}\) T", r"\(352 \times 10^{-4}\) T", r"\(176 \times 10^{-4}\) T"),
  ["D"],
  p(r"\(B = \mu_0 ni\)",
    r"\(= 4\pi \times 10^{-7} \times \frac{70}{10^{-2}} \times 2\)",
    r"\(= 4\pi \times 10^{-5} \times 70 \times 2\)",
    r"\(= 17.58 \times 10^{-3}\) T",
    r"\(= 176 \times 10^{-4}\) T"))

at(5)

q(12, "Mechanical Properties of Solids",
  p("Given below are two statement : one is labelled as Assertion A and the other is labelled as Reason R",
    "<strong>Assertion (A) :</strong> Steel is used in the construction of buildings and bridges.",
    "<strong>Reason (R) :</strong> Steel is more elastic and its elastic limit is high.",
    "In the light of above statements, choose the most appropriate answer from the options given below"),
  opts("Both A and R are correct but R is the correct explanation of A",
       "Both A and R are correct and R is the correct explanation of A",
       "A is not correct but R is correct",
       "A is correct but R is not correct"),
  ["B"],
  None)

q(13, "Units and Measurement",
  p(r"The frequency (\(\nu\)) of an oscillating liquid drop may depend upon radius (r) of the drop, density (\(\rho\)) of liquid and the surface tension (s) of the liquid as \(\nu = r^a \rho^b s^c\). The values of a, b and c respectively are :"),
  opts(r"\(\left(-\frac{3}{2}, \frac{1}{2}, \frac{1}{2}\right)\)", r"\(\left(-\frac{3}{2}, -\frac{1}{2}, \frac{1}{2}\right)\)",
       r"\(\left(\frac{3}{2}, \frac{1}{2}, -\frac{1}{2}\right)\)", r"\(\left(\frac{3}{2}, -\frac{1}{2}, \frac{1}{2}\right)\)"),
  ["B"],
  p(r"\([r] = [L]\)",
    r"\(\rho = \frac{m}{v} = ML^{-3}\)",
    r"\(S = \frac{F}{\ell} = \frac{MLT^{-2}}{L} = MT^{-2}\)",
    r"\(\nu = \frac{1}{T} = T^{-1}\)",
    r"\(T^{-1} = L^a \cdot [ML^{-3}]^b \cdot [MT^{-2}]^c\)",
    r"\(T^{-1} = L^{a-3b} \cdot M^{b+c} \cdot T^{-2c}\)",
    "By comparing",
    r"\(a - 3b = 0\), \(b + c = 0\), \(2c = 1\)",
    r"\(c = \frac{1}{2}\), \(b = -\frac{1}{2}\), \(a - 3 \times \frac{-1}{2} = 0\)",
    r"\(a = -\frac{3}{2}\)"))

q(14, "Electromagnetic Waves",
  p("The electric field and magnetic field components of an electromagnetic wave going through vacuum is described by :",
    r"\(E_x = E_0\sin(kz - \omega t)\)",
    r"\(B_y = B_0\sin(kz - \omega t)\)",
    r"Then the correct relation between \(E_0\) and \(B_0\) is given by"),
  opts(r"\(E_0B_0 = \omega k\)", r"\(E_0 = kB_0\)", r"\(kE_0 = \omega B_0\)", r"\(\omega E_0 = kB_0\)"),
  ["C"],
  p(r"\(\frac{E_0}{B_0} = \frac{\omega}{k}\)",
    r"\(\Rightarrow kE_0 = \omega B_0\)"))

q(15, "Current Electricity",
  p(r"A cell of emf 90 V is connected across series combination of two resistors each of 100 \(\Omega\) resistance. A voltmeter of resistance 400 \(\Omega\) is used to measure the potential difference across each resistor. The reading of the voltmeter will be :"),
  opts("45V", "40V", "80V", "90 V"),
  ["B"],
  p(img(15, 6, (170, 190, 420, 370), "voltmeter of 400 ohm connected across R1 = 100 ohm, in series with R2 = 100 ohm and a 90 V cell; equivalent circuit with 80 ohm in series with 100 ohm"),
    r"\(V_{R_1} = 90 \times \frac{80}{80 + 100} = 40\) V"))

at(6)

q(16, "Electromagnetic Induction",
  p("A metallic rod of length 'L' is rotated with an angular speed of '\\(\\omega\\)' normal to a uniform magnetic field 'B' about an axis passing through one end of rod as shown in figure. The induced emf will be :",
    img(16, 6, (490, 525, 690, 720), "metallic rod of length l rotating with angular speed omega about one end, in a uniform magnetic field directed into the page")),
  opts(r"\(\frac{1}{2}B^2L^2\omega\)", r"\(\frac{1}{4}B^2L^2\omega\)", r"\(\frac{1}{2}BL^2\omega\)", r"\(\frac{1}{4}B^2L\omega\)"),
  ["C"],
  p(r"\(\varepsilon = vB\ell\)",
    r"\(\int d\varepsilon = \int_0^L B(\omega x)\,dx\)",
    r"\(\varepsilon = B\omega\left[\frac{x^2}{2}\right]_0^L\)",
    r"\(\varepsilon = \frac{B\omega L^2}{2}\)"))

q(17, "Gravitation",
  p("Given below are two statements : one is labelled as Assertion A and the other is labelled as Reason R.",
    "<strong>Assertion (A) :</strong> A pendulum clock when taken at Mount Everest becomes fast.",
    "<strong>Reason (R) :</strong> The value of g (acceleration due to gravity) is less at Mount Everest than its value on the surface of earth."),
  opts("Both A and R are correct but R is Not the correct explanation of A",
       "Both A and R are correct and R is the correct explanation of A.",
       "A is not correct but R is correct",
       "A is correct but R is not correct"),
  ["C"],
  None)

at(7)

q(18, "Gravitation",
  p(r"If the distance of the earth from Sun is 1.5 \(\times\) 10<sup>6</sup> km. Then the distance of an imaginary planet from Sun, if its period of revolution is 2.83 years is :"),
  opts(r"\(6 \times 10^6\) km", r"\(3 \times 10^6\) km", r"\(6 \times 10^7\) km", r"\(3 \times 10^7\) km"),
  ["B"],
  p(r"Distance from sun to earth \(= 1.5 \times 10^6\) km",
    r"\(T_{planet} = 2.8\) earth year",
    r"Distance of planet from sun: \(\frac{T_1^2}{T_2^2} = \frac{R_1^3}{R_2^3}\)",
    r"\(\left(\frac{365}{2.8 \times 365}\right)^2 = \left(\frac{1.5 \times 10^6}{R_2}\right)^3\ ;\ \ R_2^3 = (1.5)^3 \times 10^{18} \times (2.8)^2\)",
    r"\(R_2 \simeq 3 \times 10^6\) km"))

q(19, "Thermodynamics",
  p(r"In an Isothermal change, the change in pressure and volume of a gas can be represented for three different temperature ; \(T_3 > T_2 > T_1\) as :"),
  opts(img(19, 7, (190, 585, 368, 740), "P-V graph with three hyperbolic curves; the highest curve is T3, then T2, the lowest T1"),
       img(19, 7, (415, 580, 610, 740), "P-V graph with three straight descending lines labelled T1 (lowest), T2, T3 (highest)"),
       img(19, 7, (640, 580, 830, 740), "P-V graph with three straight descending lines labelled T3 (lowest), T2, T1 (highest)"),
       img(19, 7, (860, 575, 1060, 740), "P-V graph with three hyperbolic curves; the highest curve is T1, then T2, the lowest T3")),
  ["A"],
  p(r"\(PV = nRT\)",
    r"At constant temperature \(P \propto \frac{1}{V}\) \(\Rightarrow\) curved graph between P and V, as V increases P decreases.",
    r"At temperature \(T_1\): \(P_1 = \frac{nRT_1}{V}\); at \(T_2\): \(P_2 = \frac{nRT_2}{V}\); at \(T_3\): \(P_3 = \frac{nRT_3}{V}\)",
    r"As \(T_1 &lt; T_2 &lt; T_3\) \(\Rightarrow\) \(P_1 &lt; P_2 &lt; P_3\) for a particular volume V",
    img(19, 7, (470, 1110, 700, 1300), "P-V curves for T1, T2, T3 with T3 the highest and T1 the lowest at a fixed volume")))

at(8)

q(20, "Dual Nature of Radiation and Matter",
  p(r"An \(\alpha\) – particle, a proton and an electron have the same kinetic energy. Which one of the following in correct in case of their de–Broglie wavelength :"),
  opts(r"\(\lambda_\alpha > \lambda_p < \lambda_e\)", r"\(\lambda_\alpha < \lambda_p < \lambda_e\)",
       r"\(\lambda_\alpha = \lambda_p = \lambda_e\)", r"\(\lambda_\alpha > \lambda_p > \lambda_e\)"),
  ["B"],
  p(r"\(P = \sqrt{2m(KE)}\)",
    r"\(\frac{h}{\lambda} = \sqrt{2m(KE)}\)",
    r"Hence \(\lambda \propto \frac{1}{\sqrt{m}}\)",
    r"\(\lambda_e > \lambda_p > \lambda_\alpha\)"))

q(21, "Current Electricity",
  p("If copper wire is stretched to increase its length by 20%. The percentage increase in resistance of the wire is ...............%"),
  [],
  {"value": 44, "tolerance": 0},
  p(r"\(\frac{R_1}{R_2} = \left(\frac{\ell_1}{\ell_2}\right)^2 = \left(\frac{5}{6}\right)^2 = \frac{25}{36}\)",
    r"% change in resistance \(= \frac{36 - 25}{25} \times 100 = 44\%\)"))

q(22, "Electromagnetic Induction",
  p(r"Three identical resistors with resistance R = 12 \(\Omega\) and two identical inductors with self inductance L = 5 mH are connected to an ideal battery with emf of 12 V as shown in figure. The current through the battery long after the switch has been closed will be ——— A.",
    img(22, 8, (490, 760, 700, 925), "three branches in parallel: L in series with R, a single R, and R in series with L, connected across a 12 V battery with a switch k")),
  [],
  {"value": 3, "tolerance": 0},
  p(r"At \(t \to \infty\) an inductor behaves as a closed circuit (a plain wire).",
    "All three resistors (12 \\(\\Omega\\) each) are connected in parallel with the battery.",
    r"\(R_{eq} = \frac{R}{3} = \frac{12}{3} = 4\ \Omega\)",
    r"Current from battery \(i = \frac{V}{R_{eq}} = \frac{12}{4} = 3\) A"))

at(9)

q(23, "Mechanical Properties of Fluids",
  p(r"A spherical ball of radius 1mm density 10.5 g/cc is dropped in glycerine of coefficient of viscosity 9.8 poise and density 1.5 g/cc. Viscous force on the ball when it attains constant velocity is 3696 \(\times\) 10<sup>−x</sup> N. The value of x is (Given, g = 9.8 m/s<sup>2</sup> and \(\pi = \frac{22}{7}\))"),
  [],
  {"value": 7, "tolerance": 0},
  p(r"\(v = \frac{2gr^2(d_1 - d_2)}{9\eta} = \frac{2 \times 9.8 \times 10^{-6}(10.5 - 1.5)10^3}{9 \times 98} = 2 \times 10^{-4}\) m/s",
    r"\(F = 6\pi\eta rv\)",
    r"\(= 6 \times \frac{22}{7} \times 98 \times 10^{-3} \times 2 \times 10^{-4} = 3696 \times 10^{-7}\) N"))

q(24, "Work, Energy and Power",
  p(r"A body of mass 1kg begins to move under the action of a time dependent force \(\vec{F} = (t\hat{i} + 3t^2\hat{j})\) N, where \(\hat{i}\) and \(\hat{j}\) are the unit vectors along x and y axis. The power developed by above force, at the time t = 2s, will be ——— W."),
  [],
  {"value": 100, "tolerance": 0},
  p(r"At \(t = 0\), \(v = 0\)",
    r"\(\vec{a} = t\hat{i} + 3t^2\hat{j}\)",
    r"\(d\vec{v} = \frac{t^2}{2}\hat{i} + t^3\hat{j}\ ;\ \ \vec{v} = \frac{t^2}{2}\hat{i} + t^3\hat{j}\)",
    r"\(P = \vec{F}\cdot\vec{v} = \left(t\hat{i} + 3t^2\hat{j}\right)\cdot\left(\frac{t^2}{2}\hat{i} + t^3\hat{j}\right) = \left[\frac{t^3}{2} + 3t^5\right]\)",
    r"At \(t = 2\): \(P = \frac{8}{2} + 3 \times 32 = 100\) watt"))

q(25, "Oscillations",
  p("A mass m attached to free end of a spring executes SHM with a period of 1s. If the mass is increased by 3 kg and period of oscillation increases by one second, the value of mass m is ___ kg."),
  [],
  {"value": 1, "tolerance": 0},
  p(r"Using \(T = 2\pi\sqrt{\frac{m}{k}}\)",
    r"\(\frac{T_1}{T_2} = \frac{1}{2} = \frac{2\pi\sqrt{\frac{m_1}{k}}}{2\pi\sqrt{\frac{m_2}{k}}}\)",
    r"\(\frac{m_1}{m_2} = \left(\frac{1}{2}\right)^2 = \frac{1}{4}\)",
    r"\(\frac{m_1}{m_1 + 3} = \frac{1}{4}\)",
    r"\(m_1 = 1\) kg"))

at(10)

q(26, "Nuclei",
  p(r"The energy released per fission of nucleus of <sup>240</sup>X is 200 MeV. The energy released if all the atoms in 120 g of pure <sup>240</sup>X undergo fission is ________ \(\times\) 10<sup>25</sup> MeV. (Given N<sub>A</sub> = 6 \(\times\) 10<sup>23</sup>)"),
  [],
  {"value": 6, "tolerance": 0},
  p(r"No. of atoms \(= \frac{120}{240} \times 6 \times 10^{23} = 3 \times 10^{23}\)",
    r"Total energy released \(= 3 \times 10^{23} \times 200\) MeV \(= 6 \times 10^{25}\) MeV"))

q(27, "System of Particles and Rotational Motion",
  p(r"A uniform solid cylinder with radius R and length L has moment of inertia \(I_1\), about the axis of the cylinder. A concentric solid cylinder of radius R' = R/2 and length L' = L/2 is carved out of the original cylinder. If \(I_2\) is the moment of the inertia of the carved out portion of the cylinder then \(I_1/I_2\). (Both \(I_1\) and \(I_2\) are about the axis of the cylinder)"),
  [],
  {"value": 32, "tolerance": 0},
  p(r"MOI of solid cylinder \(I_1 = \frac{1}{2}mR^2\)",
    r"Density \(\rho = \frac{m}{V} = \frac{m}{\pi R^2 \ell}\)",
    r"\(I_2 = \frac{m_2(R/2)^2}{2}\), where \(m_2 = \frac{m}{\pi R^2\ell} \times \pi\left(\frac{R}{2}\right)^2\frac{\ell}{2}\)",
    r"\(I_2 = \frac{1}{2}\frac{m}{\pi R^2\ell} \times \pi\left(\frac{R}{2}\right)^2\left(\frac{\ell}{2}\right)\left(\frac{R}{2}\right)^2 = \frac{1}{2}\frac{mR^2}{32}\)",
    r"\(\frac{I_1}{I_2} = \frac{\frac{1}{2}mR^2}{\frac{1}{2}\frac{mR^2}{32}} = \frac{32}{1}\)"))

at(11)

q(28, "Moving Charges and Magnetism",
  p(r"A single turn current loop in the shape of a right angle triangle with sides 5 cm, 12 cm, 13 cm is carrying a current of 2A. The loop is in a uniform magnetic field of magnitude 0.75 T whose direction is parallel to the current in the 13 cm side of the loop. The magnitude of the magnetic force on the 5 cm side will be \(\frac{x}{130}\) N, the value of x is ________."),
  [],
  {"value": 9, "tolerance": 0},
  p(img(28, 11, (170, 350, 470, 545), "right-angled triangle loop with the 5 cm side vertical, 12 cm side horizontal and 13 cm hypotenuse, carrying 2 A, in a field B parallel to the 13 cm side"),
    r"\(F_{5\,cm} = iB\ell\sin\theta\)",
    r"\(= 2 \times 0.75 \times \frac{5}{100} \times \frac{12}{13} = \frac{9}{130}\) N"))

q(29, "Electrostatic Potential and Capacitance",
  p(r"A parallel plate capacitor with air between the plate has a capacitance of 15pF. The separation between the plate becomes twice and the space between them is filled with a medium of dielectric constant 3.5. Then the capacitance becomes \(\frac{x}{4}\) pF. The value of x is _____"),
  [],
  {"value": 105, "tolerance": 0},
  p(r"\(C = 15\) pF \(= \frac{\epsilon_0 A}{d}\)",
    r"\(C' = \frac{k\epsilon_0 A}{2d} = \frac{3.5}{2}C = \frac{105}{4}\) pF"))

q(30, "Ray Optics and Optical Instruments",
  p(r"A convex lens of refractive index 1.5 and focal length 18 cm in air is immersed in water. The change in focal length of the lens will be _______ cm. (Given refractive index of water = 4/3)"),
  [],
  {"value": 54, "tolerance": 0},
  p(r"In air: \(\frac{1}{f} = \left(\frac{\mu_\ell}{\mu_s} - 1\right)\left(\frac{1}{R_1} - \frac{1}{R_2}\right)\)",
    r"\(\frac{1}{18} = \left(\frac{3}{2} - 1\right)\left(\frac{1}{R_1} - \frac{1}{R_2}\right)\)",
    r"\(\left(\frac{1}{R_1} - \frac{1}{R_2}\right) = \frac{1}{9}\ \ \ldots\ldots(1)\)",
    r"In water: \(\frac{1}{f'} = \left(\frac{\mu_\ell}{\mu_s} - 1\right)\left(\frac{1}{R_1} - \frac{1}{R_2}\right)\) from equation (1)",
    r"\(\frac{1}{f'} = \left(\frac{3/2}{4/3} - 1\right)\left(\frac{1}{9}\right)\)",
    r"\(\frac{1}{f'} = \frac{1}{8} \times \frac{1}{9}\)",
    r"\(f' = 72\) cm",
    r"\(\Delta f = 72 - 18 = 54\) cm"))

paper.save()
