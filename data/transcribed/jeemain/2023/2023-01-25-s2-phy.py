"""25 Jan 2023 Shift 2, Physics (Q1-Q30), from Resonance's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2023-01-25-s2-phy")
q, img, at = paper.q, paper.img, paper.at

at(2)

q(1, "Electromagnetic Induction",
  p("A wire of length 1 m moving with velocity 8 m/s at right angles to a magnetic field of 2T. The magnitude of induced emf, between the ends of wire will be ______"),
  opts("20 V", "16 V", "8 V", "12 V"),
  ["B"],
  p(img(1, 2, (200, 265, 450, 440), "a vertical wire AB of length 1 m moving to the right with velocity v = 8 m/s in a magnetic field directed into the page"),
    r"\(\varepsilon = Bv\ell\)",
    r"\(= 2 \times 8 \times 1 = 16\) V"))

q(2, "Motion in a Straight Line",
  p(r"The distance travelled by a particle is related to time t as x = 4t<sup>2</sup>. The velocity of the particle at t = 5s"),
  opts(r"8 ms<sup>-1</sup>", r"20 ms<sup>-1</sup>", r"25 ms<sup>-1</sup>", r"40 ms<sup>-1</sup>"),
  ["D"],
  p(r"\(V = dx/dt = 8t\)",
    r"\(V(5) = 8 \times 5 = 40\) m/s"),
)

q(3, "Kinetic Theory",
  p("According to law of equipartition of energy the molar specific heat of a diatomic gas at constant volume where the molecule has one additional vibrational mode is :-"),
  opts(r"\(\frac{3}{2}R\)", r"\(\frac{7}{2}R\)", r"\(\frac{9}{2}R\)", r"\(\frac{5}{2}R\)"),
  ["B"],
  p(r"\(C_v = \frac{fR}{2}\)",
    r"here \(f = 3 + 2 + 2 = 7\)",
    r"\(C_v = \frac{7R}{2}\)"))

q(4, "Oscillations",
  p(r"A particle executes simple harmonic between x = \(-A\) and x = \(+A\). If time taken by particle to go from x = 0 to \(\frac{A}{2}\) is 2 s; then time taken by particle in going from x = \(\frac{A}{2}\) to A is"),
  opts("1.5 s", "3 s", "4 s", "2 s"),
  ["C"],
  p(r"Time taken by particle to reach half of amplitude from mean position is equal to \(\frac{T}{12}\)",
    r"\(\frac{T}{12} = 2 \Rightarrow T = 24\) sec",
    "Time taken from half amplitude to extreme position",
    r"\(\frac{T}{6} = \frac{24}{6} = 4\) Sec"))

at(3)

q(5, "Current Electricity",
  p(r"The resistance of a wire is 5\(\Omega\). It's new resistance in ohm if stretched to 5 times of it's original length will be :"),
  opts("125", "5", "25", "625"),
  ["A"],
  p(r"\(R_1 = \frac{\rho\ell}{A} = \frac{\rho\ell^2}{V}\)",
    r"\(R \propto \ell^2\)",
    r"\(\frac{R_2}{R_1} = \left(\frac{5\ell}{\ell}\right)^2 = 25\)",
    r"\(R_2 = 25 \times 5 = 125\)"))

q(6, "Moving Charges and Magnetism",
  p(r"For moving coil galvanometer, the deflection in the coil is 0.05 rad when a current of 10 mA is passed through it. If the torsional constant of suspension wire is \(4.0 \times 10^{-5}\) Nm rad<sup>-1</sup>, the magnetic field is 0.01T and the number of turns in the coil is 200, the area of each turn (in cm<sup>2</sup>) is :"),
  opts("2.0", "1.0", "1.5", "0.5"),
  ["B"],
  p(r"\(\tau_{spring} = \tau_{magnetic\ field}\)",
    r"\(K\theta = MB\sin 90^\circ\)",
    r"\(K\theta = NiAB\)",
    r"\(A = \frac{K\theta}{NiB}\)",
    r"\(A = \frac{4 \times 10^{-5} \times 0.05}{200 \times 10 \times 10^{-3} \times 0.01} = 1\ \mathrm{cm^2}\)"))

q(7, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p("<strong>Statement I :</strong> When a Si sample is doped with Boron, it becomes P type and when doped by Arsenic it becomes N-type semi conductor such that P-type has excess holes and N-type has excess electrons.",
    "<strong>Statement II :</strong> When such P-type and N-type semi-conductors, are fused to make junction, a current will automatically flow which can be detected with an externally connected ammeter.",
    r"In the light of above statements, choose the <strong>most appropriate</strong> answer from the options given below"),
  opts("Statement I is correct but statement II is incorrect",
       "Both Statement I and Statement II are incorrect",
       "Statement I is incorrect but statement II is correct",
       "Both Statement I and statement II are correct"),
  ["A"],
  p(img(7, 4, (200, 112, 450, 280), "a p-n junction (P side left, n side right) with an ammeter A connected across it by a wire, reading I_A = 0"),
    "No current flows as battery is not connected"))

at(4)

q(8, "Motion in a Plane",
  p(r"Two objects are projected with same velocity 'u' however at different angles \(\alpha\) and \(\beta\) with the horizontal. If \(\alpha + \beta = 90^\circ\), the ratio of horizontal range of the first object to the 2nd object will be :"),
  opts("1 : 2", "4 : 1", "2 : 1", "1 : 1"),
  ["D"],
  p(r"Range \(= \frac{u^2\sin 2\theta}{g}\)",
    r"\(\theta_1 = \alpha\)",
    r"\(\theta_2 = \beta = 90^\circ - \alpha\)",
    r"\(\frac{R_1}{R_2} = \frac{\sin 2\theta_1}{\sin 2\theta_2} = \frac{\sin 2\alpha}{\sin(180^\circ - 2\alpha)} = \frac{1}{1}\)"))

q(9, "Thermal Properties of Matter",
  p("The graph between two temperature scales P and Q is shown in the figure. Between upper fixed point and lower fixed point there are 150 equal divisions of scale P and 100 divisions on scale Q. The relationship for conversion between two scales is given by :-",
    img(9, 4, (490, 720, 830, 900), "straight-line graph of temperature (vertical axis, up to 180) against temperature (horizontal axis, labelled degrees Q), with the vertical interval marked 150 degrees (delta t_P) and the horizontal interval marked 100 degrees (delta t_Q)")),
  opts(r"\(\frac{t_P}{100} = \frac{t_Q - 180}{150}\)", r"\(\frac{t_Q}{150} = \frac{t_P - 180}{100}\)",
       r"\(\frac{t_P}{180} = \frac{t_Q - 40}{100}\)", r"\(\frac{t_Q}{100} = \frac{t_P - 30}{150}\)"),
  ["D"],
  p(r"\(\frac{t_p - MP_p}{BP_p - MP_p} = \frac{t_Q - MP_Q}{BP_Q - MP_Q}\)",
    r"\(\frac{t_Q}{100} = \frac{t_p - 30}{150}\)"))

at(5)

q(10, "Gravitation",
  p("Every planet revolves around the sun in an elliptical orbit :-",
    "A. The force acting on a planet is inversely proportional to square of distance from sun.",
    "B. Force acting on planet in inversely proportional to product of the masses of the planet and the sun.",
    "C. The Centripetal force acting on the planet is directed away from the sun.",
    "D. The square of time period of revolution of planet around sun is directly proportional to cube of semi-major axis of elliptical orbit."),
  opts("A and D only", "B and C only", "A and C only", "C and D only"),
  ["A"],
  p(r"(A) \(F = \frac{GM_sm_p}{R^2}\)",
    r"(D) By Kepler's 3<sup>rd</sup> law",
    r"\(T^2 \propto a^3\)"))

q(11, "Dual Nature of Radiation and Matter",
  p("Given below are two statements :",
    "<strong>Statement I :</strong> Stopping potential in photoelectric effect does not depend on the power of the light source.",
    "<strong>Statement II :</strong> For a given metal, the maximum kinetic energy of the photoelectron depends on the wavelength of the incident light.",
    "In the light of above statements, choose the most appropriate answer from the options given below"),
  opts("Both Statement I and statement II are incorrect",
       "Statement I is correct but statement II is incorrect",
       "Both Statement I and statement II are correct",
       "Statement I is incorrect but statement II is correct"),
  ["C"],
  None)

q(12, "Electromagnetic Waves",
  p("Match List I with List II",
    "<table><tr><th></th><th>List I</th><th></th><th>List II</th></tr>"
    "<tr><td>A.</td><td>Troposphere</td><td>I.</td><td>Approximate 65-75 km over Earth's surface</td></tr>"
    "<tr><td>B.</td><td>E-Part of Stratosphere</td><td>II.</td><td>Approximate 300 km over Earth's surface</td></tr>"
    "<tr><td>C.</td><td>F<sub>2</sub>-Part of Thermosphere</td><td>III.</td><td>Approximate 10 km over Earth's surface</td></tr>"
    "<tr><td>D.</td><td>D-Part of Stratosphere</td><td>IV.</td><td>Approximate 100 km over Earth's surface</td></tr></table>",
    "Choose the correct answer from the options given below :"),
  opts("A-III, B-IV, C-II, D-I", "A-I, B-II, C-IV, D-III", "A-III, B-II, C-I, D-IV", "A-I, B-IV, C-III, D-II"),
  ["A"],
  None)

q(13, "Laws of Motion",
  p(r"Consider a block kept on an inclined plane (inclined at 45\(^\circ\)) as shown in the figure. If the force required to just push it up the incline is 2 times the force required to just prevent if from sliding down, the coefficient of friction between the block and inclined plane(\(\mu\)) is equal to :",
    img(13, 5, (540, 1124, 700, 1235), "a block on a plane inclined at 45 degrees to the horizontal")),
  opts("0.50", "0.33", "0.25", "0.60"),
  ["B"],
  p(r"\(mg\sin\theta + \mu mg\cos\theta = 2(mg\sin\theta - \mu mg\cos\theta)\)",
    r"\(mg\sin\theta = 3\mu mg\cos\theta\)",
    r"\(\tan\theta = 3\mu\)",
    r"\(\mu = \frac{1}{3}\)"))

at(6)

q(14, "Ray Optics and Optical Instruments",
  p("The light rays from an object have been reflected towards an observer from a standard flat mirror, the image observed by the observer are :-",
    "A. Real", "B. Erect", "C. Smaller in size then object", "D. Laterally inverted"),
  opts("B and C only", "A, C, and D only", "B and D only", "A and D only"),
  ["C"],
  p("Properties of image formation by plane mirror"))

q(15, "Gravitation",
  p(r"A body of mass m is taken from earth surface to the height h equal to twice the radius of earth (R<sub>e</sub>), the increase in potential energy will be :",
    "(g = acceleration due to gravity on the surface of Earth)"),
  opts(r"\(\frac{1}{2}mgR_e\)", r"\(3\ mgR_e\)", r"\(\frac{2}{3}mgR_e\)", r"\(\frac{1}{3}mgR_e\)"),
  ["C"],
  p(r"\(U_i = \frac{-GM_em}{R_e}\)",
    r"\(U_F = \frac{-GM_em}{3R_e}\)",
    r"\(\Delta U = U_F - U_i = \frac{2GM_em}{3R_e}\)",
    r"\(= \frac{2GM_em}{3R_e} \times \frac{R_e}{R_e} = \frac{2}{3}\,mgR_e\)"))

q(16, "Electric Charges and Fields",
  p(r"A point charge of 10 \(\mu\)C is placed at the origin. At what location on the X-axis should a point charge of 40 \(\mu\)C be placed so that the net electric field is zero at x = 2 cm on the X-axis?"),
  opts(r"x = \(-4\) cm", "x - 4 cm", "x = 8 cm", "x = 6 cm"),
  ["D"],
  p(r"The 10 \(\mu\)C charge is at (0, 0), the point where E = 0 is (2 cm, 0), and the 40 \(\mu\)C charge is at (x cm, 0).",
    r"At x = 2 ; \(E_1 + E_2 = 0\)",
    r"\(\frac{k(10\mu C)}{(2 \times 10^{-2})^2} = \frac{k \times 40}{((x-2) \times 10^{-2})^2}\)",
    r"\(x = 6\)"))

at(7)

q(17, "Units and Measurement",
  p("Match List I with List II",
    "<table><tr><th></th><th>List I</th><th></th><th>List II</th></tr>"
    r"<tr><td>A.</td><td>Young's Modulus (Y)</td><td>I.</td><td>\([ML^{-1}T^{-1}]\)</td></tr>"
    r"<tr><td>B.</td><td>Co-efficient of Viscosity (\(\eta\))</td><td>II.</td><td>\([ML^{2}T^{-1}]\)</td></tr>"
    r"<tr><td>C.</td><td>Planck's Constant (h)</td><td>III.</td><td>\([ML^{-1}T^{-2}]\)</td></tr>"
    r"<tr><td>D.</td><td>Work Function (\(\varphi\))</td><td>IV.</td><td>\([ML^{2}T^{-2}]\)</td></tr></table>",
    "Choose the correct answer from the options given below :"),
  opts("A-I, B-III, C-IV, D-II", "A-I, B-II, C-III, D-IV", "A-II, B-III, C-IV, D-I", "A-III, B-I, C-II, D-IV"),
  ["D"],
  p(r"(A) \(Y = \frac{F}{A}\frac{L_o}{\Delta L}\)",
    r"(B) \(\eta = \frac{Fd}{Av}\)",
    r"(C) \(h = \frac{E\lambda}{C}\)",
    r"(D) \(\phi = hv - eV_0\)"))

q(18, "Thermodynamics",
  p("Match List I with List II",
    "<table><tr><th></th><th>List I</th><th></th><th>List II</th></tr>"
    "<tr><td>A.</td><td>Isothermal Process</td><td>I.</td><td>Work done by the gas decreases internal energy</td></tr>"
    "<tr><td>B.</td><td>Adiabatic Process</td><td>II.</td><td>No change in internal energy</td></tr>"
    "<tr><td>C.</td><td>Isochoric Process</td><td>III.</td><td>The heat absorbed goes partly to increase internal energy and partly to do work</td></tr>"
    "<tr><td>D.</td><td>Isobaric Process</td><td>IV.</td><td>No work is done on or by the gas</td></tr></table>",
    "Choose the correct answer from the options given below :"),
  opts("A-I, B-II, C-IV, D-III", "A-II, B-I, C-IV, D-III", "A-I, B-II, C-III, D-IV", "A-II, B-I, C-III, D-IV"),
  ["B"],
  p("<table><tr><td>Isothermal Process</td><td>Temperature constant</td></tr>"
    r"<tr><td>Adiabatic Process</td><td>No heat transfer \(\Delta Q = 0\)</td></tr>"
    r"<tr><td>Isochoric Process</td><td>Volume constant \(\Delta V = 0\)</td></tr>"
    r"<tr><td>Isobaric Process</td><td>Pressure constant \(\Delta P = 0\)</td></tr></table>"))

at(8)

q(19, "Electromagnetic Induction",
  p("Match List I with List II",
    "<table><tr><th></th><th>List I</th><th></th><th>List II</th></tr>"
    r"<tr><td>A.</td><td>Gauss's Law in Electrostatics</td><td>I.</td><td>\(\oint \vec{E}\cdot d\vec{l} = -\frac{d\phi_B}{dt}\)</td></tr>"
    r"<tr><td>B.</td><td>Faraday's law</td><td>II.</td><td>\(\oint \vec{B}\cdot d\vec{A} = 0\)</td></tr>"
    r"<tr><td>C.</td><td>Gauss's Law in Magnetism</td><td>III.</td><td>\(\oint \vec{B}\cdot d\vec{l} = \mu_0 i_c + \mu_0\epsilon_0\frac{d\phi_E}{dt}\)</td></tr>"
    r"<tr><td>D.</td><td>Ampere-Maxwell Law</td><td>IV.</td><td>\(\oint \vec{E}\cdot d\vec{s} = \frac{q}{\epsilon_0}\)</td></tr></table>",
    "Choose the correct answer from the options given below :"),
  opts("A-I, B-II, C-III, D-IV", "A-IV, B-I, C-II, D-III", "A-III, B-IV, C-I, D-II", "A-II, B-III, C-IV, D-I"),
  ["B"],
  p("Maxwell's Equations"),
)

q(20, "Atoms",
  p("The energy levels of an atom is shown in figure.",
    img(20, 8, (440, 635, 780, 815), "energy level diagram: levels 1 (0.0 eV), 2 (-2.2 eV), 3 (-5.2 eV) and 4 (-10.0 eV); transition A from 1 to 2, B from 1 to 3, C from 2 to 3 and D from 1 to 4"),
    r"Which one of these transitions will result in the emission of a photon of wavelength 124.1 mm ?",
    r"Given (h = \(6.62 \times 10^{-34}\) Js)"),
  opts("D", "B", "A", "C"),
  ["A"],
  p(r"\(E = \frac{1241}{\lambda(\mathrm{nm})}\) eV",
    r"\(E = \frac{1241}{124.1}\)",
    r"\(E = 10\) eV"),
  note="The question prints the wavelength as 124.1 mm; the working uses 124.1 nm (energy 10 eV, transition D). Kept as printed.")

at(9)

q(21, "Current Electricity",
  p("Two cells are connected between points A and B as shown. Cell 1 has emf of 12 V and internal resistance of 3\\(\\Omega\\). Cell 2 has emf of 6 V and internal resistance of 6\\(\\Omega\\). An external resistor R of 4\\(\\Omega\\) is connected across A and B. The current flowing through R will be ______ A.",
    img(21, 9, (460, 185, 780, 320), "two cells in parallel between A and B: cell 1 of 12 V with 3 ohm and cell 2 of 6 V with 6 ohm")),
  [], {"value": 1, "tolerance": 0},
  p(r"\(E_{eq} = \frac{\frac{12}{3} + \frac{6}{6}}{\frac{1}{3} + \frac{1}{6}} = 10\) V \(\qquad r_{eq} = 2\ \Omega\)",
    r"\(I_{4\Omega} = \frac{10}{2 + 4} = \frac{5}{3}\) Amp. \(= 1.67\) Amp."),
  status="NEEDS_REVIEW",
  note="Check the cell polarities in NTA's official figure. If the two cells aid each other (as the source's working takes and the printed figure seems to show), E = 10 V, r = 2 Ω and I = 5/3 ≈ 1.67 A (rounds to 2); if they oppose, E = (4 - 1)/(1/2) = 6 V and I = 6/6 = 1 A, matching the printed key 1. Key 1 kept until checked.")

q(22, "Ray Optics and Optical Instruments",
  p("An object is placed on the principal axis of convex of focal length 10cm as shown. A plane mirror is placed on the other side of lens at a distance of 20cm. The image produced by the plane mirror is 5cm inside the mirror. The distance of the object from the lens is ______ cm.",
    img(22, 9, (480, 620, 740, 770), "object O on the principal axis of a convex lens L, with a plane mirror M 20 cm to the right of the lens")),
  [], {"value": 30, "tolerance": 0},
  p("Final image is 5 cm behind mirror means image formed by lens is 5 cm infront of mirror.",
    r"\(\therefore\) v = 15 cm for lens",
    r"\(\frac{1}{v} - \frac{1}{u} = \frac{1}{f}\)",
    r"\(\frac{1}{15} - \frac{1}{u} = \frac{1}{10}\ ;\ \frac{1}{u} = \frac{1}{15} - \frac{1}{10}\)",
    r"\(u = -30\) cm"))

q(23, "Work, Energy and Power",
  p("A body of mass 1 kg collides head on elastically with a stationary body of mass 3kg. After collision, the smaller body reverses its direction of motion and moves with a speed of 2 m/s. The initial speed of the smaller body before collision is ______ ms<sup>-1</sup>."),
  [], {"value": 4, "tolerance": 0},
  p(r"Before collision: \(m_1 = 1\) kg moving with \(u_1\), \(m_2 = 3\) kg at rest (\(u_2 = 0\)).",
    r"After collision: \(m_1\) moves back with \(v_1 = 2\) m/s, \(m_2\) moves forward with \(v_2\).",
    r"\(m_1u_1 = m_1 \times (-2) + 3 \times v_2\)",
    r"\(u_1 = -2 + 3v_2\ \ \ldots(1)\)",
    r"\(e = \frac{v_2 - (-2)}{u_1 - 0}\)  (\(e = 1\))",
    r"\(u_1 = v_2 + 2\ \ \ldots(2)\)",
    "by equation 1 and 2",
    r"\(u_1 = 4\) m/s",
    r"\(v_2 = 2\)"))

q(24, "Waves",
  p(r"A train blowing a whistle of frequency 320 Hz approaches an observer standing on the platform at a speed of 66 m/s. The frequency observed by the observer will be (given speed of sound = 330 ms<sup>-1</sup>) ______ Hz."),
  [], {"value": 400, "tolerance": 0},
  p(r"\(f = f_0\left[\frac{V}{V - V_{source}}\right]\)",
    r"given \(V = 330\) m/s, \(V_{source} = 66\) m/s, \(f_0 = 320\) Hz",
    r"\(= 320\left[\frac{330}{330 - 66}\right]\)",
    r"\(= 400\)"))

q(25, "Electrostatic Potential and Capacitance",
  p(r"A capacitor has capacitance 5\(\mu\)F when it's parallel plates are separated by air medium of thickness d. A slab of material of dielectric constant 1.5 having area equal to that of plates but thickness \(\frac{d}{2}\) is inserted between the plates. Capacitance of the capacitor in the presence of slab will be ______ \(\mu\)F."),
  [], {"value": 6, "tolerance": 0},
  p(img(25, 11, (200, 135, 480, 280), "parallel plate capacitor with a dielectric slab of constant k filling half the gap and air in the other half"),
    r"\(C_1 = \frac{2\varepsilon_0Ak_1}{d}\) \(\qquad\) \(C_2 = \frac{2\varepsilon_0Ak_2}{d}\)",
    r"\(C_1\) and \(C_2\) are in series",
    r"\(\frac{1}{C} = \frac{1}{C_1} + \frac{1}{C_2}\)",
    r"\(= \frac{d}{2\varepsilon_0Ak_1} + \frac{d}{2\varepsilon_0Ak_2}\)",
    r"\(= \frac{d}{2\varepsilon_0A}\left[\frac{1}{k_1} + \frac{1}{k_2}\right]\)",
    r"\(\frac{1}{C} = \frac{d}{2\varepsilon_0A}\left[\frac{k_1 + k_2}{k_1k_2}\right]\)",
    r"\(C_{eq} = \frac{\varepsilon_0A}{d}\left(\frac{2k_1k_2}{k_1 + k_2}\right)\)",
    r"\(C_{eq} = C\left(\frac{2k_1k_2}{k_1 + k_2}\right)\)",
    r"\(k_1 = k,\ k_2 = 1\)",
    r"\(C_{eq} = C\left(\frac{2k}{k + 1}\right) = \frac{2Ck}{k + 1}\)",
    r"\(C_{eq} = \frac{2 \times 5 \times 1.5}{1.5 + 1}\)",
    r"\(C_{eq} = 6\ \mu\)F"))

at(11)

q(26, "Moving Charges and Magnetism",
  p(r"Two long parallel wires carrying current 8A and 15A in opposite directions are placed at a distance of 7cm from each other. A point P is at equidistant from both the wires such that the lines joining the point P to the wires are perpendicular to each other. The magnitude of magnetic field at P is ______ \(10^{-6}\)T.",
    r"(Given : \(\sqrt{2} = 1.4\))"),
  [], {"value": 68, "tolerance": 0},
  p(img(26, 12, (210, 130, 520, 405), "two long wires 7 cm apart carrying 8 A (into the page, left) and 15 A (out of the page, right); point P is at distance r = 3.5 root 2 from each, with the lines to the wires at 45 degrees to the line joining them, and fields B1 and B2 at P perpendicular to each other"),
    r"\(B = \frac{\mu_0}{2\pi r}\,i\)",
    r"\(B_1 = \frac{\mu_0}{2\pi} \times \frac{8}{3.5\sqrt{2}}\)",
    r"\(B_2 = \frac{\mu_0}{2\pi} \times \frac{15}{3.5\sqrt{2}}\)",
    r"\(B_{net} = \sqrt{B_1^2 + B_2^2}\)",
    r"\(B_{net} = \frac{\mu_0}{2\pi} \times \frac{1}{3.5\sqrt{2}} \times \sqrt{8^2 + 15^2}\)",
    r"\(B_{net} = \frac{\mu_0}{2\pi} \times \frac{1}{3.5\sqrt{2}} \times 17\)",
    r"\(B_{net} = 68 \times 10^{-6}\) T"))

q(27, "System of Particles and Rotational Motion",
  p(r"If a solid sphere of mass 5kg and a disc of mass 4kg have the same radius. Then the ratio of moment of inertia of the disc about a tangent in its plane to the moment of inertia of the sphere about its tangent will be \(\frac{x}{7}\). Then the value of x is ______."),
  [], {"value": 5, "tolerance": 0},
  p(r"\(I_1 = \frac{2}{5}MR^2 + MR^2\) \(\qquad\) \(I_2 = \frac{mR^2}{4} + mR^2\)",
    r"\(= \frac{7}{5}MR^2 = \frac{7}{5} \times 5R^2 = 7R^2\) \(\qquad\) \(= \frac{5}{4}mR^2 = \frac{5}{4} \times 4R^2 = 5R^2\)",
    r"\(\frac{I_1}{I_2} = \frac{7R^2}{5R^2}\)",
    r"\(\frac{I_1}{I_2} = \frac{7}{5}\)"),
  note="In the working I_1 is the sphere and I_2 the disc, so the ratio asked (disc to sphere) is I_2/I_1 = 5/7, giving x = 5 as printed; the working stops at I_1/I_2 = 7/5.")

at(12)

q(28, "Mechanical Properties of Fluids",
  p(r"A spherical drop of liquid splits into 1000 identical spherical drops. If \(u_i\) is the surface energy of the original drop and \(u_f\) is the total surface energy of the resulting drops, the (ignoring evaporation), \(\frac{u_f}{u_i} = \left(\frac{10}{x}\right)\). The value of x is ______ :"),
  [], {"value": 1, "tolerance": 0},
  p(r"\(n \times \frac{4}{3}\pi r^3 = \frac{4}{3}\pi R^3\)",
    r"\(1000 \times r^3 = R^3\)",
    r"\(r = R/10\)",
    r"\(u_i = T \times 4\pi R^2\)",
    r"\(u_f = n \times T \times 4\pi \times r^2\)",
    r"\(\frac{u_i}{u_f} = \frac{R^2}{r^2 n} = \frac{R^2 \times 100}{R^2 \times 1000} = \frac{1}{10}\)"))

q(29, "Nuclei",
  p(r"A nucleus disintegrates into two smaller parts, which have their velocities in the ratio 3 : 2. The ratio of their nuclear sizes will be \(\left(\frac{x}{3}\right)^{\frac{1}{3}}\). The value of 'x' is :"),
  [], {"value": 2, "tolerance": 0},
  p("By Liner momentum conservation",
    r"\(m_1v_1 = m_2v_2\)",
    r"\(\frac{m_1}{m_2} = \frac{2}{3}\)",
    r"\(\frac{m_1}{m_2} = \frac{\rho V_1}{\rho V_2} = \frac{2}{3}\)",
    r"\(\frac{R_1}{R_2} = \left[\frac{2}{3}\right]^{1/3}\)",
    r"by comparing \(x = 2\)"))

q(30, "Alternating Current",
  p(r"A series LCR circuit is connected to an AC source of 220V, 50 Hz. The circuit contains a resistance R = 80\(\Omega\), an inductor of inductive reactance \(X_L\) = 70\(\Omega\), and a capacitor of capacitive reactance \(X_C\) = 130\(\Omega\). The power factor of circuit is \(\frac{x}{10}\). The value of x is :"),
  [], {"value": 8, "tolerance": 0},
  p(img(30, 14, (200, 113, 570, 270), "series circuit of an inductor (X_L = 70 ohm), a resistor (80 ohm) and a capacitor (X_C = 130 ohm) with a 220 V AC source"),
    r"Power factor; \(\cos\phi = \frac{R}{Z} = \frac{R}{\sqrt{R^2 + (X_L - X_C)^2}}\)",
    r"\(= \frac{80}{\sqrt{80^2 + (130 - 70)^2}} = \frac{80}{100} = \frac{8}{10}\)",
    r"\(= x = 8\)"))

paper.save()
