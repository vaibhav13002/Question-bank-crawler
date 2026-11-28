"""3 Apr 2025 Shift 2, Physics (Q26-Q50), from Career Point's whole-paper questions-and-solutions PDF (pages 8-12)."""
from transcribe.kit import Paper, opts, p

paper = Paper("2025-04-03-s2-phy")
q, img, at = paper.q, paper.img, paper.at


def tt(rows):
    head = "<tr><th>A</th><th>B</th><th>C</th></tr>"
    body = "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in rows)
    return f"<table>{head}{body}</table>"


at(8)

q(26, "Magnetism and Matter",
  p(r"A magnetic dipole experiences a torque of \(80\sqrt{3}\) N m when placed in uniform magnetic field in such a way that dipole moment makes angle of 60° with magnetic field. The potential energy of the dipole is :"),
  opts("–80 J", r"\(-40\sqrt{3}\) J", "–60 J", "80 J"),
  ["A"],
  p(r"\(\tau = MB\sin\theta\)",
    r"\(U = -MB\cos\theta\)",
    r"\(\frac{U}{\tau} = -\cot\theta\)",
    r"\(U = -80\sqrt{3} \times \frac{1}{\sqrt{3}} = -80\) J"))

q(27, "Work, Energy and Power",
  p(r"Consider two blocks A and B of masses \(m_1 = 10\) kg and \(m_2 = 5\) kg that are placed on a frictionless table. The block A moves with a constant speed v = 3 m/s towards the block B kept at rest. A spring with spring constant k = 3000 N/m is attached with the block B as shown in the figure.",
    img(27, 8, (185, 832, 572, 932), "block A (m1 = 10 kg) moving with speed v towards block B (m2 = 5 kg) which has a spring of k = 3000 N/m attached on its left side, on a frictionless surface"),
    "After the collision, suppose that the blocks A and B, along with the spring in constant compression state, move together, then the compression in the spring is, (Neglect the mass of the spring)"),
  opts("0.2 m", "0.3 m", "0.4 m", "0.1 m"),
  ["D"],
  p("COLM",
    r"\(10 \times 3 + 5 \times 0 = 15V_C\)",
    r"\(V_C = 2\) m/s",
    "COME",
    r"\(\frac{1}{2}kx^2 = \left|\frac{1}{2}(m + m)V_C^2 - \frac{1}{2}mv_0^2\right|\)",
    r"\(1500x^2 = \left|\frac{1}{2} \times 15 \times 2^2 - \frac{1}{2} \times 10 \times 3^2\right|\)",
    r"\(1500x^2 = |30 - 45|\)",
    r"\(x^2 = \frac{15}{1500}\)",
    r"\(x = \frac{1}{10} = 0.1\) m"))

q(28, "Atoms",
  p("Given below are two statements : one is labelled as <strong>Assertion A</strong> and the other is labelled as <strong>Reason R</strong>.",
    "<strong>Assertion A :</strong> The Bohr model is applicable to hydrogen and hydrogen-like atoms only",
    "<strong>Reason R :</strong> The formulation of Bohr model does not include repulsive force between electrons.",
    "In the light of the above statements, choose the <strong>correct</strong> answer from the options given below :"),
  opts("<strong>A</strong> is true but <strong>R</strong> is false",
       "<strong>A</strong> is false but <strong>R</strong> is true",
       "Both <strong>A</strong> and <strong>R</strong> are true but <strong>R</strong> is <strong>NOT</strong> the correct explanation of <strong>A</strong>",
       "Both <strong>A</strong> and <strong>R</strong> are true and <strong>R</strong> is the correct explanation of <strong>A</strong>"),
  ["D"],
  p("Assertion is correct as a fact, Reason is correct as there are no two electrons for repulsion.",
    "Therefore (4) is most appropriate response"))

q(29, "Thermodynamics",
  p(r"An ideal gas exists in a state with pressure \(P_0\), volume \(V_0\). It is isothermally expanded to 4 times of its initial volume \((V_0)\), then isobarically compressed to its original volume. Finally the system is heated isochorically to bring it to its initial state. The amount of heat exchanged in this process is"),
  opts(r"\(P_0V_0(\ln 2 - 0.25)\)", r"\(P_0V_0(2\ln 2 - 0.75)\)",
       r"\(P_0V_0(2\ln 2 - 0.25)\)", r"\(P_0V_0(\ln 2 - 0.75)\)"),
  ["B"],
  p(img(29, 8, (775, 982, 968, 1172), "P-V diagram: A (P0, V0, T0) isothermal to B (P0/4, 4V0), isobaric from B to C (P0/4, V0), isochoric from C back to A"),
    r"\(\Delta Q = \Delta U + \Delta W\)",
    r"For cyclic process \(\Delta Q = \Delta W\)",
    r"\(W = W_{AB} + W_{BC} + W_{CA}\)",
    r"\(= P_0V_0 \ln\frac{4V_0}{V_0} + \frac{P_0}{4}(V_0 - 4V_0) + 0\)",
    r"\(= P_0V_0 \ln 4 - \frac{3}{4}P_0V_0\)",
    r"\(= P_0V_0(2\ln 2 - 0.75)\)"))

at(9)

q(30, "Motion in a Plane",
  p(r"A particle is projected with velocity u so that its horizontal range is three times the maximum height attained by it. The horizontal range of the projectile is given as \(\frac{nu^2}{25g}\), where value of n is :",
    "(Given, 'g' is the acceleration due to gravity.)"),
  opts("18", "6", "12", "24"),
  ["D"],
  p("R = 3H",
    r"\(\frac{u^2\sin 2\theta}{g} = \frac{3u^2\sin^2\theta}{2g}\)",
    r"\(2\sin\theta\cos\theta = \frac{3}{2}\sin\theta\sin\theta\)",
    r"\(\frac{4}{3} = \tan\theta\)",
    r"\(\theta = 53^\circ\)",
    r"\(R = \frac{u^2}{g} \times 2 \times \frac{4}{5} \times \frac{3}{5} = \frac{24}{25}\frac{u^2}{g}\)"))

q(31, "Wave Optics",
  p(r"A monochromatic light of frequency \(5 \times 10^{14}\) Hz travelling through air, is incident on a medium of refractive index '2'. Wavelength of the refracted light will be :"),
  opts("400 nm", "300 nm", "600 nm", "500 nm"),
  ["B"],
  p(r"\(v = \nu\lambda\)",
    r"As \(\mu = 2\) therefore; speed \(c \to \frac{c}{2}\)",
    r"\(\lambda_r = \frac{c}{2\nu} = \frac{3 \times 10^8}{2 \times 5 \times 10^{14}} = 3 \times 10^{8-15}\) m",
    r"\(= 3 \times 10^{-7} \times 10^9\) nm = 300 nm"))

q(32, "Work, Energy and Power",
  p(r"A block of mass 1 kg, moving along x with speed \(v_i = 10\) m/s enters a rough region ranging from x = 0.1 m to x = 1.9 m. The retarding force acting on the block in this range is \(F_r = -kx\) N, with k = 10 N/m. Then the final speed of the block as it crosses rough region is."),
  opts("6 m/s", "10 m/s", "4 m/s", "8 m/s"),
  ["D"],
  p(r"\(W = \Delta K\)",
    r"So \(|W_f|\) = loss in KE",
    r"\(\frac{1}{2}k\left((1.9)^2 - (0.1)^2\right) = \frac{1}{2} \times 1 \times (10^2 - v^2)\)",
    r"\(10 \times 1.8 \times 2 = 100 - v^2\)",
    r"\(v^2 = 64\)",
    "v = 8 m/s"))

q(33, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p("The truth table corresponding to the circuit given below is :",
    img(33, 9, (732, 160, 1078, 236), "inputs A and B go to an OR gate; the OR output and input A go to an AND gate whose output is C")),
  opts(tt([(0, 0, 1), (0, 1, 0), (1, 0, 0), (1, 1, 0)]),
       tt([(0, 0, 0), (0, 1, 0), (1, 0, 1), (1, 1, 1)]),
       tt([(0, 0, 1), (1, 0, 0), (0, 1, 0), (1, 1, 0)]),
       tt([(0, 0, 0), (1, 0, 0), (0, 1, 0), (1, 1, 1)])),
  ["B"],
  p(r"Logic : \(C = A \cdot (A + B)\)",
    r"\(= A \cdot A + A \cdot B\)",
    r"\(= A + A \cdot B\)",
    r"\(= A(1 + B)\)",
    "C = A"))

q(34, "Wave Optics",
  p("Two monochromatic light beams have intensities in the ratio 1 : 9. An interference pattern is obtained by these beams. The ratio of the intensities of maximum to minimum is"),
  opts("3 : 1", "9 : 1", "8 : 1", "4 : 1"),
  ["D"],
  p(r"\(\frac{I_{max}}{I_{min}} = \frac{\left(\sqrt{I_1} + \sqrt{I_2}\right)^2}{\left(\sqrt{I_1} - \sqrt{I_2}\right)^2} = \frac{(1 + 3)^2}{(1 - 3)^2} = \frac{16}{4} = 4\)"))

q(35, "Waves",
  p("In the resonance experiment, two air columns (closed at one end) of 100 cm and 120 cm long, give 15 beats per second when each one is sounding in the respective fundamental modes. The velocity of sound in the air column is"),
  opts("370 m/s", "340 m/s", "360 m/s", "335 m/s"),
  ["C"],
  p(r"\(f_0 = \frac{v}{4L}\)",
    r"\(\Delta f = \frac{v}{4}\left\lbrace\frac{1}{1} - \frac{1}{1.2}\right\rbrace\)",
    r"\(\frac{15 \times 4 \times 1.2}{0.2} = v\)",
    "360 = v"))

at(10)

q(36, "Wave Optics",
  p("Width of one of the two slits in a Young's double slit interference experiment is half of the other slit. The ratio of the maximum to the minimum intensity in the interference pattern is"),
  opts(r"\(\left(2\sqrt{2} + 1\right) : \left(2\sqrt{2} - 1\right)\)", "3 : 1", "9 : 1",
       r"\(\left(3 + 2\sqrt{2}\right) : \left(3 - 2\sqrt{2}\right)\)"),
  ["D"],
  p(r"Intensity \(\propto\) slit width",
    r"\(I_1 = I_0\),",
    r"\(I_2 = 2I_0\);",
    r"\(\frac{I_{max}}{I_{min}} = \frac{\left(\sqrt{2I_0} + \sqrt{I_0}\right)^2}{\left(\sqrt{2I_0} - \sqrt{I_0}\right)^2} = \frac{(\sqrt{2} + 1)^2}{(\sqrt{2} - 1)^2} = \frac{3 + 2\sqrt{2}}{3 - 2\sqrt{2}}\)"))

q(37, "Moving Charges and Magnetism",
  p("Given below are two statements: one is labelled as <strong>Assertion A</strong> and the other is labelled as <strong>Reason R</strong>",
    r"<strong>Assertion A</strong> : If Oxygen ion \((\mathrm{O^{-2}})\) and Hydrogen ion \((\mathrm{H^+})\) enter normal to the magnetic field with equal momentum, then the path of \(\mathrm{O^{-2}}\) ion has a smaller curvature than that of \(\mathrm{H^+}\).",
    "<strong>Reason R</strong> : A proton with same linear momentum as an electron will form a path of smaller radius of curvature on entering a uniform magnetic field perpendicularly.",
    "In the light of the above statements, choose the <strong>correct</strong> answer from the options given below"),
  opts("<strong>A</strong> is true but <strong>R</strong> is false",
       "Both <strong>A</strong> and <strong>R</strong> are true and R is the correct explanation of <strong>A</strong>",
       "Both <strong>A</strong> and <strong>R</strong> are true but <strong>R</strong> is <strong>NOT</strong> the correct explanation of <strong>A</strong>",
       "<strong>A</strong> is false but <strong>R</strong> is true"),
  ["A"],
  p(r"\(R = \frac{mv}{qB}\)",
    r"(A) mv, B are same for \(\mathrm{O^{2-}}\) & \(\mathrm{H^+}\) therefore \(R \propto \frac{1}{|q|}\) therefore (A) is correct",
    r"(B) \(R = \frac{mv}{qB}\); mv, q, B are same both therefore (R) is incorrect"),
  note="Checked: R = p/(qB), so O2- has the smaller radius (A read as smaller radius of curvature); proton and electron with equal p have equal radius, so R is false; only option (1) fits.")

q(38, "Alternating Current",
  p("An electric bulb rated as 100W – 220 V is connected to an ac source of rms voltage 220 V. The peak value of current through the bulb is"),
  opts("0.64 A", "0.32 A", "0.45 A", "2.2 A"),
  ["A"],
  p(r"\(R_B = \frac{V^2}{P} = \frac{220 \times 220}{100} = 484\)",
    r"\(I_{rms} = \frac{V_{rms}}{R} = \frac{220}{484} = \frac{10}{22} = \frac{5}{11}\)",
    r"\(I_0 = \frac{5\sqrt{2}}{11} \approx \frac{7.07}{11} \approx 0.64\)"))

q(39, "Units and Measurement",
  p("Match the <strong>List-I</strong> with <strong>List-II</strong>.",
    r"<table><tr><th></th><th>List-I</th><th></th><th>List-II</th></tr>"
    r"<tr><td>A.</td><td>Boltzmann constant</td><td>I.</td><td>ML<sup>2</sup>T<sup>–1</sup></td></tr>"
    r"<tr><td>B.</td><td>Coefficient of viscosity</td><td>II.</td><td>MLT<sup>–3</sup>K<sup>–1</sup></td></tr>"
    r"<tr><td>C.</td><td>Planck's constant</td><td>III.</td><td>ML<sup>2</sup>T<sup>–2</sup>K<sup>–1</sup></td></tr>"
    r"<tr><td>D.</td><td>Thermal conductivity</td><td>IV.</td><td>ML<sup>–1</sup>T<sup>–1</sup></td></tr></table>",
    "Choose the <strong>correct</strong> answer from the options given below:"),
  opts("A – III, B – IV, C – I, D – II", "A – III, B – II, C – I, D – IV",
       "A – II, B – III, C – IV, D – I", "A – III, B – IV, C – II, D – I"),
  ["A"],
  p(r"kT = Energy \(\Rightarrow k = \mathrm{ML^2T^{-2}K^{-1}}\)",
    r"A \(\to\) III",
    r"\(F = 6\pi\eta rv \Rightarrow \eta = \frac{\mathrm{MLT^{-2}}}{\mathrm{LLT^{-1}}}\)",
    r"\(\eta = \mathrm{ML^{-1}T^{-1}}\)",
    r"B \(\to\) IV",
    r"\(E = h\nu \Rightarrow h = \mathrm{ML^2T^{-1}}\)",
    r"C \(\to\) I",
    r"\(H = \frac{kA\Delta T}{l} \Rightarrow k = \frac{\mathrm{ML^2T^{-3}}}{\mathrm{LK}} = \mathrm{MLT^{-3}K^{-1}}\)",
    r"D \(\to\) II"))

q(40, "Electrostatic Potential and Capacitance",
  p("Using a battery, a 100 pF capacitor is charged to 60 V and then the battery is removed. After that, a second uncharged capacitor is connected to the first capacitor in parallel. If the final voltage across the second capacitor is 20 V, its capacitance is: (in pF)"),
  opts("100", "400", "200", "600"),
  ["C"],
  p("Q = CV",
    r"i.e. \(Q = 60 \times 100\) pC",
    "When new capacitance C' is connected",
    "Then Q = (C + C')V",
    r"\(60 \times 100 = (100 + C') \times 20\)",
    "200 = C'"))

at(11)

q(41, "Motion in a Straight Line",
  p("A particle moves along the x-axis and has its displacement x varying with time t according to the equation :",
    r"\(x = c_0(t^2 - 2) + c(t - 2)^2\)",
    r"Where \(c_0\) and c are constants of the appropriate dimensions. Then, which of the following statements is correct ?"),
  opts(r"The acceleration of the particle is \(2c_0\)",
       "The initial velocity of the particle is 4c",
       "The acceleration of the particle is 2c",
       r"The acceleration of the particle is \(2(c + c_0)\)"),
  ["D"],
  p(r"\(x = c_0(t^2 - 2) + c(t^2 + 4 - 4t)\)",
    r"\(v = c_0(2t) + c(2t - 4)\)",
    "at t = 0",
    "v = –4c",
    r"\(a = 2c_0 + 2c\)"))

q(42, "Current Electricity",
  p("A motor operating on 100 V draws a current of 1 A. If the efficiency of the motor is 91.6%, then the loss of power in units of cal/s is"),
  opts("4", "6.2", "8.4", "2"),
  ["D"],
  p(r"\(P_0 = 100 \times 1 = 100\) W",
    r"Loss \(= (1 - \eta)P_0 = \frac{8.4}{100} \times 100 = 8.4\) J",
    r"Loss \(= \frac{8.4}{4.2}\) cal = 2"))

q(43, "Mechanical Properties of Fluids",
  p(r"Two cylindrical vessels of equal cross sectional area of 2m<sup>2</sup> contain water upto heights 10m and 6m, respectively. If the vessels are connected at their bottom then the work done by the force of gravity is (Density of water is 10<sup>3</sup> kg/m<sup>3</sup> and g = 10 m/s<sup>2</sup>)"),
  opts(r"\(4 \times 10^4\) J", r"\(8 \times 10^4\) J", r"\(6 \times 10^4\) J", r"\(1 \times 10^5\) J"),
  ["B"],
  p(img(43, 11, (185, 1215, 536, 1402), "two connected cylindrical vessels with initial water heights 10 and 6 and common final level 8; the 2 m layer above 8 in the first vessel (shaded) moves to the second vessel"),
    "Effectively shaded portion has descended",
    r"\(|W| = \Delta m g\Delta h\)",
    r"\(= (\rho 2A)g \times 2\)",
    r"\(= 10^3 \times 2 \times 40\)",
    r"\(= 8 \times 10^4\) J"))

q(44, "Mechanical Properties of Fluids",
  p(r"A solid steel ball of diameter 3.6 mm acquired terminal velocity \(2.45 \times 10^{-2}\) m/s while falling under gravity through an oil of density 925 kg m<sup>–3</sup>. Take density of steel as 7825 kg m<sup>–3</sup> and g as 9.8 m/s<sup>2</sup>. The viscosity of the oil in SI unit is"),
  opts("2.18", "1.68", "2.38", "1.99"),
  ["D"],
  p(r"\(V = \frac{2}{9}\frac{r^2g(\sigma - \rho)}{\eta}\)",
    r"\(\eta = \frac{2}{9} \times \frac{1.8 \times 1.8 \times 10^{-6} \times 10}{2.45 \times 10^{-2}}\left\lbrace 7825 - 925\right\rbrace\)",
    r"\(\approx 2\)"))

q(45, "Kinetic Theory",
  p("Pressure of an ideal gas, contained in a closed vessel, is increased by 0.4% when heated by 1°C. Its initial temperature must be:"),
  opts("25°C", "250°C", "250 K", "2500 K"),
  ["C"],
  p("For constant volume",
    r"\(\frac{P}{T}\) = constant",
    r"\(\frac{\Delta P}{P} = \frac{\Delta T}{T}\)",
    r"\(\frac{0.4}{100} = \frac{1}{T}\)",
    r"\(T = \frac{100}{0.4} = 250\) K"))

q(46, "Current Electricity",
  p(r"Two cells of emfs 1 V and 2 V and internal resistances 2 Ω and 1 Ω, respectively, are connected in series with an external resistance of 6 Ω. The total current in the circuit is \(I_1\). Now the same two cells in parallel configuration are connected to same external resistance. In this case, the total current drawn is \(I_2\). The value of \(\left(\frac{I_1}{I_2}\right)\) is \(\frac{x}{3}\). The value of x is ________"),
  [],
  {"value": 4, "tolerance": 0},
  p(r"\(I_1 = \frac{\varepsilon_1 + \varepsilon_2}{r_1 + r_2 + R} = \frac{1 + 2}{2 + 1 + 6} = \frac{3}{9} = \frac{1}{3}\)",
    r"\(I_2 = \frac{\left(\frac{\varepsilon_1}{r_1} + \frac{\varepsilon_2}{r_2}\right) \Big/ \left(\frac{1}{r_1} + \frac{1}{r_2}\right)}{\frac{r_1r_2}{r_1 + r_2} + R} = \frac{\left(\frac{1}{2} + \frac{2}{1}\right) \Big/ \left(\frac{1}{2} + \frac{1}{1}\right)}{\frac{1 \times 2}{3} + 6} = \frac{5 \times 2 \times 3}{2 \times 3 \times 20} = \frac{1}{4}\)",
    r"\(\frac{I_1}{I_2} = \frac{1}{3} \times \frac{4}{1} = \frac{4}{3}\)"))

at(12)

q(47, "Atoms",
  p("An electron in the hydrogen atom initially in the fourth excited state makes a transition to nth energy state by emitting a photon of energy 2.86 eV. The integer value of n will be ________."),
  [],
  {"value": 2, "tolerance": 0},
  p(r"\(E_n = 13.6\left(\frac{1}{n_1^2} - \frac{1}{n_2^2}\right)\)",
    r"\(2.86 = 13.6\left|-\frac{1}{25} + \frac{1}{n^2}\right|\)",
    r"\(\Rightarrow \frac{2.86}{13.6} + \frac{1}{25} = \frac{1}{n^2}\)",
    r"\(\frac{1}{n^2} = 0.25\)",
    r"\(n^2 = 4\)",
    r"\(\Rightarrow n = 2\)"))

q(48, "Units and Measurement",
  p(r"A physical quantity C is related to four other quantities p, q, r and s as follows \(C = \frac{pq^2}{r^3\sqrt{s}}\).",
    "The percentage errors in the measurement of p, q, r and s are 1%, 2%, 3% and 2%, respectively. The percentage error in the measurement of C will be ________ %."),
  [],
  {"value": 15, "tolerance": 0},
  p(r"\(\frac{\Delta C}{C} = \frac{\Delta p}{p} + 2\frac{\Delta q}{q} + \frac{3\Delta r}{r} + \frac{1}{2}\frac{\Delta s}{s}\)",
    r"%error \(= 1 + 2 \times 2 + 3 \times 3 + \frac{1}{2} \times 2\)",
    r"\(= 1 + 4 + 9 + 1\)",
    r"\(= 15\)"))

q(49, "Ray Optics and Optical Instruments",
  p(r"Light from a point source in air falls on a spherical glass surface (refractive index, \(\mu = 1.5\) and radius of curvature = 50 cm). The image is formed at a distance of 200 cm from the glass surface inside the glass. The magnitude of distance of the light source from the glass surface is ________ m."),
  [],
  {"value": 4, "tolerance": 0},
  p(img(49, 12, (730, 305, 1000, 471), "convex spherical surface of radius R = 50 cm separating air (mu = 1) on the left from glass (mu = 1.5) on the right, with the image point inside the glass"),
    "V = 200 cm",
    r"\(\frac{\mu_2}{v} - \frac{\mu_1}{u} = \frac{\mu_2 - \mu_1}{R}\)",
    r"\(\frac{1.5}{200} - \frac{1}{u} = \frac{1.5 - 1}{50} = \frac{1}{100}\)",
    r"\(\frac{1}{u} = \frac{15}{2000} - \frac{1}{100} = \frac{15 - 20}{2000} = \frac{-5}{2000}\)",
    "u = –400 cm = –4m"))

q(50, "Mechanical Properties of Fluids",
  p("The excess pressure inside a soap bubble A in air is half the excess pressure inside another soap bubble B in air. If the volume of the bubble A is n times the volume of the bubble B, then, the value of n is ________."),
  [],
  {"value": 8, "tolerance": 0},
  p(r"\(\frac{4s}{r_1} = \frac{1}{2}\left(\frac{4s}{r_2}\right)\)",
    r"\(r_1 = 2r_2\)",
    r"Ratio \(= \frac{\frac{4}{3}\pi r_1^3}{\frac{4}{3}\pi r_2^3} = 8\)"))

paper.save()
