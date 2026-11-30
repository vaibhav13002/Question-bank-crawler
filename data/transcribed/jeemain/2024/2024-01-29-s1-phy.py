"""29 Jan 2024 Shift 1, Physics (Q1-Q30), from Career Point's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2024-01-29-s1-phy")
q, img, at = paper.q, paper.img, paper.at

at(1)

q(1, "Moving Charges and Magnetism",
  p(r"The deflection in moving coil galvanometer falls from 25 divisions to 5 division when a shunt of 24 Ω is applied. The resistance of galvanometer coil will be :"),
  opts("100 Ω", "12 Ω", "96 Ω", "48 Ω"),
  ["C"],
  p("i ∝ number of divisions",
    r"\(\therefore 5(R_G) = (25 - 5)(24)\)",
    r"\(R_G = 96\ \Omega\)"))

q(2, "Electromagnetic Waves",
  p("Match List-I with List-II",
    r"<table><tr><th></th><th>List-I</th><th></th><th>List-II</th></tr>"
    r"<tr><td>a.</td><td>\(\oint \vec{B} \cdot \vec{d\ell} = \mu_0 i_c + \mu_0 \varepsilon_0 \frac{d\phi_E}{dt}\)</td><td>(i)</td><td>Gauss law for electricity</td></tr>"
    r"<tr><td>b.</td><td>\(\oint \vec{E} \cdot \vec{d\ell} = \frac{d\phi_B}{dt}\)</td><td>(ii)</td><td>Gauss's law for magnetism</td></tr>"
    r"<tr><td>c.</td><td>\(\oint \vec{E} \cdot \vec{dA} = \frac{Q}{\varepsilon_0}\)</td><td>(iii)</td><td>Faraday law</td></tr>"
    r"<tr><td>d.</td><td>\(\oint \vec{B} \cdot \vec{dA} = 0\)</td><td>(iv)</td><td>Ampere-Maxwell law</td></tr></table>",
    "Choose the correct answer from the options given below :"),
  opts("a(iv), b(iii), c(i), d(ii)", "a(ii), b(iii), c(i), d(iv)", "a(iv), b(i), c(iii), d(ii)", "a(i), b(ii), c(iii), d(iv)"),
  ["A"],
  p(r"\(\oint \vec{E} \cdot \vec{dA} = \frac{Q}{\varepsilon_0}\) (Gauss's law)",
    r"\(\oint \vec{E} \cdot \vec{d\ell} = \frac{d\phi_B}{dt}\) (Faraday law)",
    "a(iv), b(iii), c(i), d(ii)"))

q(3, "Gravitation",
  p("At what distance above and below the surface of the earth a body will have same weight. (take radius of earth as R.)"),
  opts(r"\(\frac{\sqrt{5}R - R}{2}\)", r"\(\sqrt{5}R - R\)", r"\(\frac{R}{2}\)", r"\(\frac{\sqrt{3}R - R}{2}\)"),
  ["A"],
  p(r"\(g\frac{R^2}{(R + h)^2} = g\left(1 - \frac{h}{R}\right)\)",
    r"\(h = \left(\frac{\sqrt{5} - 1}{2}\right)R\)"))

at(2)

q(4, "Ray Optics and Optical Instruments",
  p("A biconvex lens of refractive index 1.5 has a focal length of 20 cm in air. Its focal length when immersed in a liquid of refractive index 1.6 will be :"),
  opts("+16 cm", "+160 cm", "–160 cm", "–16 cm"),
  ["C"],
  p(r"\(\frac{1}{f_{air}} = (1.5 - 1)\left(\frac{2}{R}\right) \Rightarrow R = 20\) cm",
    r"\(\frac{1}{f_{liq}} = \left(\frac{1.5}{1.6} - 1\right)\left(\frac{2}{20}\right)\)",
    r"\(f_{liq} = -160\) cm"))

q(5, "Kinetic Theory",
  p(r"Two vessels A and B are of the same size and are at same temperature. A contains 1 g of hydrogen and B contains 1 g of oxygen. \(P_A\) and \(P_B\) are the pressure of the gases in A and B respectively, then \(\frac{P_A}{P_B}\) is-"),
  opts("4", "32", "8", "16"),
  ["D"],
  p(r"\(\because PV = nRT\)",
    r"\(n_A = \frac{1}{2}\), \(n_B = \frac{1}{32}\)",
    r"\(\frac{P_A}{P_B} = \frac{32}{2} = 16\)"))

q(6, "Nuclei",
  p(r"The explosive in a hydrogen bomb is a mixture of \(_1\mathrm{H}^2\), \(_1\mathrm{H}^3\) and \(_3\mathrm{Li}^6\) in some condensed form. The chain reaction is given by",
    r"\(_3\mathrm{Li}^6 + {}_0\mathrm{n}^1 \rightarrow {}_2\mathrm{He}^4 + {}_1\mathrm{H}^3\)",
    r"\(_1\mathrm{H}^2 + {}_1\mathrm{H}^3 \rightarrow {}_2\mathrm{He}^4 + {}_0\mathrm{n}^1\)",
    "During the explosion the energy released is approximately",
    r"[Given : M(Li) = 6.01690 amu, M(\(_1\mathrm{H}^2\)) = 2.01471 amu, M(\(_2\mathrm{He}^4\)) = 4.00388 amu, and 1 amu = 931.5 MeV]"),
  opts("22.22 MeV", "16.48 MeV", "28.12 MeV", "12.64 MeV"),
  ["A"],
  p("Q value = energy released",
    r"\(= c^2[m({}_3\mathrm{Li}^6) + m({}_0\mathrm{n}^1) - m({}_2\mathrm{He}^4) - m({}_1\mathrm{H}^3) + m({}_1\mathrm{H}^2) + m({}_1\mathrm{H}^3) - m({}_2\mathrm{He}^4) - m({}_0\mathrm{n}^1)]\)",
    "= 22.22 MeV"))

q(7, "Laws of Motion",
  p("If the radius of curvature of the path of two particles of same mass are in the ratio 3 : 4, then in order to have constant centripetal force, their velocities will be in the ratio of :"),
  opts(r"\(\sqrt{3} : 1\)", r"\(2 : \sqrt{3}\)", r"\(\sqrt{3} : 2\)", r"\(1 : \sqrt{3}\)"),
  ["C"],
  p(r"\(\frac{mv_1^2}{R_1} = \frac{mv_2^2}{R_2}\)",
    r"\(\Rightarrow \frac{v_1}{v_2} = \sqrt{\frac{R_1}{R_2}} = \frac{\sqrt{3}}{2}\)"))

q(8, "Work, Energy and Power",
  p("A block of mass 100 kg slides over a distance of 10 m on a horizontal surface. If the co-efficient of friction between the surface is 0.4, then the work done against friction (in J) is :"),
  opts("4200", "4000", "4500", "3900"),
  ["B"],
  p(r"\(W_f = |\mu mg x|\)",
    r"\(= 0.4 \times 100 \times 10 \times 10\)",
    "= 4000 J"))

at(3)

q(9, "Dual Nature of Radiation and Matter",
  p("The de-Broglie wavelength of an electron is the same as that of a photon. If velocity of electron is 25% of the velocity of light, then the ratio of K.E. of electron and K.E. of photon will be"),
  opts(r"\(\frac{1}{8}\)", r"\(\frac{1}{1}\)", r"\(\frac{1}{4}\)", r"\(\frac{8}{1}\)"),
  ["A"],
  p(r"\(\frac{v_e}{v_p} = \frac{1}{4}\) and \(p_e = p_p\)",
    r"\(\therefore \frac{KE_e}{KE_p} = \frac{\frac{1}{2}(p_e)v_e}{(p_p)v_p} = \frac{1}{8}\)"))

q(10, "Moving Charges and Magnetism",
  p(r"A galvanometer having coil resistance 10 Ω shows a full scale deflection for a current of 3mA. For it to measure a current of 8A, the value of the shunt should be :"),
  opts(r"\(3 \times 10^{-3}\ \Omega\)", r"\(4.85 \times 10^{-3}\ \Omega\)", r"\(3.75 \times 10^{-3}\ \Omega\)", r"\(2.75 \times 10^{-3}\ \Omega\)"),
  ["C"],
  p(r"\(i_G(G) = (i - i_G)s\)",
    r"\(\therefore s = 3.75 \times 10^{-3}\ \Omega\)"))

q(11, "Units and Measurement",
  p(r"The resistance \(R = \frac{V}{I}\) where V = (200 ± 5) V and I = (20 ± 0.2) A, the percentage error in the measurement of R is-"),
  opts("3.5 %", "3%", "5.5%", "7%"),
  ["A"],
  p(r"\(\frac{\Delta R}{R} = \frac{\Delta V}{V} + \frac{\Delta I}{I}\)",
    r"\(\therefore \frac{\Delta R}{R} \times 100 = 3.5\ \%\)"))

q(12, "Electric Charges and Fields",
  p("Two charges of 5Q and –2Q are situated at the points (3a, 0) and (–5a, 0) respectively. The electric flux through a sphere of radius ‘4a’ having center at origin is-"),
  opts(r"\(\frac{2Q}{\varepsilon_0}\)", r"\(\frac{3Q}{\varepsilon_0}\)", r"\(\frac{7Q}{\varepsilon_0}\)", r"\(\frac{5Q}{\varepsilon_0}\)"),
  ["D"],
  p(r"\(\phi = \frac{q_{enclosed}}{\varepsilon_0}\)",
    r"\(= \frac{5Q}{\varepsilon_0}\)"))

q(13, "Mechanical Properties of Fluids",
  p("Given below are two statements:",
    "<strong>Statement I:</strong> If a capillary tube is immersed first in cold water and then in hot water, the height of capillary rise will be smaller in hot water.",
    "<strong>Statement II:</strong> If a capillary tube is immersed first in cold water and then in hot water, the height of capillary rise will be smaller in cold water.",
    "In the light of the above statements, choose the most appropriate from the options given below"),
  opts("Statement I is false but Statement II is true", "Both Statement I and Statement II are true",
       "Both Statement I and Statement II are false", "Statement I is true but Statement II is false"),
  ["D"],
  p("As temperature increases, surface tension decreases. And [h ∝ surface tension]"))

at(4)

q(14, "Thermodynamics",
  p("A thermodynamic system is taken from an original state A to an intermediate state B by a linear process as shown in the figure. It's volume is then reduced to the original value from B to C by an isobaric process. The total work done by the gas from A to B and B to C would be:",
    img(14, 4, (280, 178, 655, 462), "P-V graph: A at (3 m³, 8000 dyne/cm²) joined by a straight line to B at (7 m³, 4000 dyne/cm²), then isobaric B to C at (3 m³, 4000 dyne/cm²), and C up to A")),
  opts("1200 J", "2200 J", "600 J", "33800 J"),
  ["A", "B", "C", "D"],
  p(r"Work done \(= \frac{1}{2}(4)(4000) \times 10^{-1}\) J",
    "= 800 J",
    "No option is matching"),
  status="BONUS",
  key="Bonus on review (Career Point: no option correct)",
  note="No option is correct: W(A to B) = 6000 × 4 × 0.1 = 2400 J and W(B to C) = -4000 × 4 × 0.1 = -1600 J (1 dyne/cm² = 0.1 Pa), so the total is 800 J, which is not among the options.")

q(15, "Ray Optics and Optical Instruments",
  p("A convex mirror of radius of curvature 30 cm forms an image that is half the size of the object. The object distance is-"),
  opts("15 cm", "45 cm", "–45 cm", "–15 cm"),
  ["D"],
  p(r"\(m = \frac{1}{2} = \frac{-v}{u}\)",
    r"\(\Rightarrow v = -\frac{u}{2}\)",
    "Now",
    r"\(\frac{1}{v} + \frac{1}{u} = \frac{1}{15}\)",
    r"\(\frac{-2}{u} + \frac{1}{u} = \frac{1}{15}\)",
    r"\(u = -15\) cm"))

q(16, "Motion in a Straight Line",
  p(r"A body starts moving from rest with constant acceleration covers displacement \(S_1\) in first (p – 1) seconds and \(S_2\) in first p seconds. The displacement \(S_1 + S_2\) will be made in time:"),
  opts(r"\((2p^2 - 2p + 1)\)s", r"\((2p + 1)\)", r"\(\sqrt{(2p^2 - 2p + 1)}\)s", r"\((2p - 1)\)s"),
  ["C"],
  p(r"\(S_1 = \frac{1}{2}a(p - 1)^2\)",
    r"\(S_2 = \frac{1}{2}a(p)^2\)",
    r"\(\therefore S_1 + S_2 = \frac{1}{2}a(p^2 + 1 - 2p + p^2)\)",
    r"\(= \frac{1}{2}at^2\)",
    r"\(\therefore t = \sqrt{2p^2 - 2p + 1}\)"))

at(5)

q(17, "Alternating Current",
  p("A capacitor of capacitance 100 μF is charged to a potential of 12 V and connected to a 6.4 mH inductor to produce oscillations. The maximum current in the circuit would be:"),
  opts("2.0 A", "1.2 A", "1.5 A", "3.2 A"),
  ["C"],
  p(r"\(i = Q\omega\)",
    r"\(= CV\sqrt{\frac{1}{LC}}\)",
    r"\(= \sqrt{\frac{C}{L}}V = \sqrt{\frac{100 \times 10^{-6}}{6.4 \times 10^{-3}}}(12) = \frac{1}{8}(12) = 1.5\) A"),
  note=r"Solution corrected: source writes C/L as 10^-2/(64 × 10^-4); C/L = 10^-4/(6.4 × 10^-3) = 1/64.")

q(18, "Work, Energy and Power",
  p(r"The potential energy function (in J) of a particle in a region of space is given as U = (2x<sup>2</sup> + 3y<sup>2</sup> + 2z). Here x, y and z are in meter. The magnitude of x component of force (in N) acting on the particle at point P(1, 2, 3)m is:"),
  opts("6", "8", "2", "4"),
  ["D"],
  p(r"\(F_x = -\frac{\partial U}{\partial x} = -4x\)",
    r"\(\therefore\) magnitude = 4 N"))

q(19, "Current Electricity",
  p(r"The electric current through a wire varies with time as \(I = I_0 + \beta t\), where \(I_0\) = 20 A and \(\beta\) = 3 A/s. The amount of electric charge crossed through a section of the wire in 20 s is:"),
  opts("800 C", "1600 C", "80 C", "1000 C"),
  ["D"],
  p(r"\(\Delta q = \int i\, dt\)",
    r"\(= \int_0^{20} (20 + 3t)\, dt = \left[20t + \frac{3t^2}{2}\right]_0^{20} = 1000\) C"))

q(20, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p(r"In the given circuit, the breakdown voltage of the Zener diode is 3.0 V. What is the value of \(I_z\)?",
    img(20, 5, (280, 945, 625, 1178), "10 V battery in series with a 1 kΩ resistor feeding a Zener diode between A and B in parallel with a 2 kΩ load between C and D")),
  opts("7 mA", "5.5 mA", "3.3 mA", "10 mA"),
  ["B"],
  p("Current through 1 kΩ = 7 mA, which divides into 5.5 mA through the Zener diode and 1.5 mA through the 2 kΩ load.",
    r"\(i_Z = \left(\frac{7\text{ V}}{1\text{ k}\Omega} - \frac{3\text{ V}}{2\text{ k}\Omega}\right) = 5.5\) mA"))

at(6)

q(21, "Mechanical Properties of Fluids",
  p(r"In a test experiment on a model aeroplane in wind tunnel, the flow speeds on the upper and lower surfaces of the wings are 70 ms<sup>–1</sup> and 65 ms<sup>–1</sup> respectively. If the area is 2 m<sup>2</sup>, the lift of the wing is ________N. (Given density of air = 1.2 kg m<sup>–3</sup>)"),
  [],
  {"value": 810, "tolerance": 0},
  p(r"\(F = \Delta P(A)\)",
    r"\(= \frac{1}{2}\rho(v_u^2 - v_L^2)(A)\)",
    r"\(= \frac{1}{2}1.2(70^2 - 65^2)2\)",
    "= 810 N"))

q(22, "System of Particles and Rotational Motion",
  p(r"A cylinder is rolling down on an inclined plane of inclination 60°. It’s acceleration during rolling down will be \(\frac{x}{\sqrt{3}}\) m/s<sup>2</sup>, where x = __________ (use g = 10 m/s<sup>2</sup>)"),
  [],
  {"value": 10, "tolerance": 0},
  p(r"\(a = \frac{g\sin\theta}{1 + \frac{I}{mR^2}}\) \(\left(\because I = \frac{mR^2}{2}\right)\)",
    r"\(= \frac{2g\sin 60^\circ}{3}\)",
    r"\(= \frac{10}{\sqrt{3}}\) m/s<sup>2</sup>"))

q(23, "Motion in a Plane",
  p(r"A ball rolls off the top of a stairway with horizontal velocity u. The steps are 0.1 m high and 0.1 m wide. The minimum velocity u with which that ball just hits the step 5 of the stairway will be \(\sqrt{x}\) ms<sup>–1</sup> where x = _______ [use g = 10 m/s<sup>2</sup>]"),
  [],
  {"value": 2, "tolerance": 0},
  p("To hit 5<sup>th</sup> step it should just cross the 4th step.",
    r"\(\therefore\) Range = 0.4 m, Height = 0.4 m.",
    r"\(\therefore R = u\sqrt{\frac{2H}{g}}\)",
    r"\(0.4 = u\sqrt{\frac{2(0.4)}{10}}\)",
    r"\(u = \sqrt{2}\) m/s"))

q(24, "Magnetism and Matter",
  p(r"The magnetic potential due to a magnetic dipole at a point on its axis situated at a distance of 20 cm from its center is 1.5 × 10<sup>–5</sup> T m. The magnetic moment of the dipole is ______ A m<sup>2</sup>. (Given : \(\frac{\mu_0}{4\pi} = 10^{-7}\) T mA<sup>–1</sup>)"),
  [],
  {"value": 6, "tolerance": 0},
  p(r"\(V_{axial} = \frac{\mu_0}{4\pi}\frac{M}{r^2}\)",
    r"\(\therefore 1.5 \times 10^{-5} = 10^{-7}\frac{M}{(20 \times 10^{-2})^2}\)",
    r"\(\Rightarrow M = 6\) Am<sup>2</sup>"))

at(7)

q(25, "Electric Charges and Fields",
  p(r"A electron is moving under the influence of the electric field of a uniformly charged infinite plane sheet S having surface charge density \(+\sigma\). The electron at t = 0 is at a distance of 1 m from S and has a speed of 1 m/s. The maximum value of \(\sigma\) if the electron strikes S at t = 1 s is \(\alpha\left[\frac{m\epsilon_0}{e}\right]\frac{C}{m^2}\), the value of \(\alpha\) is _________."),
  [],
  {"value": 8, "tolerance": 0},
  p(r"e<sup>–</sup> should be thrown away from sheet.",
    r"\(\because s = ut + \frac{1}{2}at^2\)",
    r"\(-1 = 1(1) + \frac{1}{2}\left(\frac{-\sigma e}{2\epsilon_0 m}\right)(1)^2\)",
    r"\(\therefore \sigma = \frac{8\epsilon_0 m}{e}\)"))

q(26, "Oscillations",
  p(r"When the displacement of a simple harmonic oscillator is one third of its amplitude, the ratio of total energy to the kinetic energy is \(\frac{x}{8}\), where x = _________."),
  [],
  {"value": 9, "tolerance": 0},
  p(r"\(\frac{T.E}{K.E} = \frac{\frac{1}{2}KA^2}{\frac{1}{2}K(A^2 - x^2)} = \frac{9}{8}\)"))

q(27, "Wave Optics",
  p(r"In a double slit experiment shown in figure, when light of wavelength 400 nm is used, dark fringe is observed at P. If D = 0.2 m, the minimum distance between the slits \(S_1\) and \(S_2\) is __________ mm.",
    img(27, 7, (280, 772, 672, 1000), "source on the axis at distance D before the slit plane in line with S2, S1 a distance d above S2, point P on the same axis at distance D beyond the slits")),
  [],
  {"value": 0.2, "tolerance": 0},
  p(r"\(\Delta x = \frac{\lambda}{2}\) (for min. d)",
    r"\(2\left[\sqrt{D^2 + d^2} - D\right] = 200 \times 10^{-9}\)",
    r"\(D\left(1 + \frac{d^2}{2D^2}\right) - D = 10^{-7}\)",
    r"\(\frac{d^2}{20} = 10^{-7}\)",
    r"\(\Rightarrow d^2 = 2 \times (0.2) \times 10^{-7} = 4 \times 10^{-8}\) m<sup>2</sup>",
    r"\(d = 2 \times 10^{-4}\) m = 0.2 mm"))

at(8)

q(28, "Electrostatic Potential and Capacitance",
  p(r"A 16 Ω wire is bend to form a square loop. A 9 V battery with internal resistance 1 Ω is connected across one of its sides. If a 4 μF capacitor is connected across one of its diagonals, the energy stored by the capacitor will be \(\frac{x}{2}\) μJ. Where x = __________."),
  [],
  {"value": 81, "tolerance": 0},
  p(r"\(i_{battery} = \frac{9}{3 + 1} = \frac{9}{4}\) A",
    r"\((\Delta V)_{cap.} = \frac{9}{4}\left(\frac{1}{4}\right)(8) = \frac{9}{2}\) V",
    r"\(\Delta U = \frac{1}{2}CV^2\)",
    r"\(= \frac{1}{2}(4)\left(\frac{9}{2}\right)^2\) μJ \(= \frac{81}{2}\) μJ",
    "x = 81"))

q(29, "Atoms",
  p(r"When a hydrogen atom going from n = 2 to n = 1 emits a photon, its recoil speed is \(\frac{x}{5}\) m/s. Where x = _________ . (Use mass of hydrogen atom = 1.6 × 10<sup>–27</sup> kg)"),
  [],
  {"value": 17, "tolerance": 0},
  p(r"\(\Delta E = 13.6\left(1 - \frac{1}{4}\right) = \frac{3(13.6)}{4}\) eV",
    r"now, \(v = \frac{p}{m} = \frac{E}{mC}\)",
    r"\(= \frac{\frac{3}{4}(13.6) \times 1.6 \times 10^{-19}}{3 \times 10^{8} \times 1.6 \times 10^{-27}} = \frac{17}{5}\) m/s"))

q(30, "Electromagnetic Induction",
  p(r"A square loop of side 10 cm and resistance 0.7 Ω is placed vertically in east-west plane. A uniform magnetic field of 0.20 T is set up across the plane in north east direction. The magnetic field is decreased to zero in 1 s at a steady rate. Then magnitude of induced emf is \(\sqrt{x} \times 10^{-3}\) V. The value of x is _________ ."),
  [],
  {"value": 2, "tolerance": 0},
  p(r"\(\varepsilon_{ind} = \frac{\Delta\phi}{\Delta t} = \frac{BA\cos 45^\circ - 0}{\Delta t}\)",
    r"\(= \frac{0.2(10^{-2})\left(\frac{1}{\sqrt{2}}\right)}{1}\)",
    "x = 2"))

paper.save()
