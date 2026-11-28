"""24 Jan 2025 Shift 2, Physics (Q26-Q50), from Resonance's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2025-01-24-s2-phy")
q, img, at = paper.q, paper.img, paper.at

at(2)

q(26, "Motion in a Plane",
  p(r"The position vector of a moving body at any instant of time is given \(\vec{r} = (5t^2\hat{i} - 5t\hat{j})\) m. The magnitude and direction of velocity at t = 2 s is"),
  opts(r"\(5\sqrt{15}\) m/s, making an angle of \(\tan^{-1} 4\) with +ve X axis",
       r"\(5\sqrt{17}\) m/s, making an angle of \(\tan^{-1} 4\) with +ve X axis",
       r"\(5\sqrt{17}\) m/s, making an angle of \(\tan^{-1} 4\) with −ve Y axis",
       r"\(5\sqrt{15}\) m/s, making an angle of \(\tan^{-1} 4\) with −ve Y axis"),
  ["C"],
  p(r"\(\vec{r} = (5t^2\hat{i} - 5t\hat{j})\)",
    r"\(\vec{V} = \frac{d\vec{r}}{dt} = 10t\hat{i} - 5\hat{j}\)",
    r"\(\vec{V}_{t=2} = 20\hat{i} - 5\hat{j}\)",
    r"\(|\vec{V}| = \sqrt{20^2 + 5^2} = \sqrt{425} = 5\sqrt{17}\) m/s",
    r"\(\tan\alpha = \frac{20}{5}\)",
    r"\(\tan\alpha = 4\)",
    r"\(\alpha = \tan^{-1} 4\) from (−) Y axis"))

q(27, "System of Particles and Rotational Motion",
  p("A solid sphere is rolling without slipping on a horizontal plane. The ratio of the linear kinetic energy of the centre of mass of the sphere and rotational kinetic energy is:"),
  opts(r"\(\frac{3}{4}\)", r"\(\frac{5}{2}\)", r"\(\frac{4}{3}\)", r"\(\frac{2}{5}\)"),
  ["B"],
  p(r"\(\frac{K_{\text{Translation}}}{K_{\text{Rotation}}} = \frac{\frac{1}{2}mV_{cm}^2}{\frac{1}{2}I_{cm}\omega^2} = \frac{\frac{1}{2}mV_{cm}^2}{\frac{1}{2}\left(\frac{2}{5}MR^2\right)\frac{V_{cm}^2}{R^2}} = \frac{5}{2}\)"))

q(28, "Electric Charges and Fields",
  p(r"A small uncharged conducting sphere is placed in contact with an identical sphere but having \(4 \times 10^{-8}\) C charge and then removed to a distance such that the force of repulsion between them is \(9 \times 10^{-3}\) N. The distance between them is (Take \(\frac{1}{4\pi\varepsilon_0}\) as \(9 \times 10^9\) in SI units)"),
  opts("2 cm", "3 cm", "1 cm", "4 cm"),
  ["A"],
  p(r"\(q = 0\), \(q = 4 \times 10^{-8}\) C",
    r"Touched and removed: each sphere has charge \(\frac{q}{2}\), separated by distance d.",
    r"\(F = \frac{kq^2}{4r^2}\)",
    r"\(9 \times 10^{-3} = \frac{9 \times 10^9 \times 16 \times 10^{-16}}{4r^2}\)",
    r"\(r^2 = \frac{16}{4} \times 10^{12-16}\)",
    r"\(r^2 = 4 \times 10^{-4}\) m\(^2\)",
    r"\(r = 2 \times 10^{-2}\) m",
    r"\(r = 2\) cm"))

at(3)

q(29, "Thermal Properties of Matter",
  p("Which of the following figure represents the relation between Celsius and Fahrenheit temperatures?"),
  opts(img(29, 3, (200, 362, 450, 612), "C against F: straight line with negative slope"),
       img(29, 3, (635, 362, 900, 612), "C against F: straight line with positive slope, cutting the C axis below the origin"),
       img(29, 3, (200, 612, 450, 860), "C against F: straight line with positive slope through the origin"),
       img(29, 3, (675, 612, 920, 860), "C against F: straight line with negative slope through the origin")),
  ["B"],
  p(r"\(\frac{C}{5} = \frac{F - 32}{9}\)",
    r"\(C = \frac{5}{9}F - \frac{160}{9} = mF + c\)",
    r"\(m = \frac{5}{9}\), \(c = \frac{-160}{9}\)",
    img(29, 3, (170, 1070, 440, 1315), "C against F: line with positive slope and negative C intercept"),
    "Correct Ans. (2)"))

at(4)

q(30, "Electrostatic Potential and Capacitance",
  p(img(30, 4, (170, 138, 690, 328), "Configuration (1): charges +q0 at corners A, B, C, D of a square; Configuration (2): charges +q0 at mid-points G, E, H, F of the sides"),
    r"In the first configuration (1) as shown in the figure four identical charge \((q_0)\) are kept at the corner A, B, C and D of square of side length 'a'. In the second configuration (2), the same charges are shifted to mid points G, E, H and F, of the square. If \(K = \frac{1}{4\pi\varepsilon_0}\), the difference between the potential energies of configuration (2) and (1) is given by:"),
  opts(r"\(\frac{kq_0^2}{a}\left[3 - \sqrt{2}\right]\)", r"\(\frac{kq_0^2}{a}\left[3\sqrt{2} - 2\right]\)",
       r"\(\frac{kq_0^2}{a}\left[4\sqrt{2} - 2\right]\)", r"\(\frac{kq_0^2}{a}\left[4 - 2\sqrt{2}\right]\)"),
  ["B"],
  p(img(30, 4, (200, 578, 600, 724), "charges at the corners of a square of side a; charges at the mid-points of the sides forming a square of side a/√2"),
    r"\(U_1 = \frac{4Kq_0^2}{a} + \frac{2Kq_0^2}{\sqrt{2}a}\)",
    r"\(U_2 = \frac{4Kq_0^2}{\left(a/\sqrt{2}\right)} + \frac{2Kq_0^2}{a} = 4\sqrt{2}\frac{Kq_0^2}{a} + 2\frac{Kq_0^2}{a}\)",
    r"\(U_2 - U_1 = \frac{Kq_0^2}{a}\left[4\sqrt{2} + 2 - 4 - \sqrt{2}\right] = \frac{Kq_0^2}{a}\left[3\sqrt{2} - 2\right]\)"))

q(31, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p("The output of the circuit is low (zero) for :",
    img(31, 4, (170, 1060, 600, 1152), "x and y feed an OR gate whose output goes to both inputs of a NOR gate"),
    "(A) x = 0, y = 0<br>(B) x = 0, y = 1<br>(C) x = 1, y = 0<br>(D) x = 1, y = 1",
    "Choose the correct answer from the options given below :"),
  opts("(A), (B), and (C) only", "(A), (C), and (D) only", "(A), (B), and (D) only", "(B), (C), and (D) only"),
  ["D"],
  p(img(31, 5, (165, 140, 640, 250), "OR gate output x+y fed to both inputs of a NOR gate giving the complement of (x+y)+(x+y)"),
    r"<table><tr><th>x</th><th>y</th><th>(x+y)</th><th>(x+y)+x+y</th><th>\(\overline{(x+y)+(x+y)}\)</th></tr>"
    r"<tr><td>0</td><td>0</td><td>0</td><td>0</td><td>1</td></tr>"
    r"<tr><td>0</td><td>1</td><td>1</td><td>1</td><td>0</td></tr>"
    r"<tr><td>1</td><td>0</td><td>1</td><td>1</td><td>0</td></tr>"
    r"<tr><td>1</td><td>1</td><td>1</td><td>1</td><td>0</td></tr></table>"))

at(5)

q(32, "Units and Measurement",
  p("The energy E and momentum p of moving body of mass m are related by some equation. Given that c represents the speed of light, identify the correct equation"),
  opts(r"\(E^2 = pc^2 + m^2c^4\)", r"\(E^2 = p^2c^2 + m^2c^4\)", r"\(E^2 = p^2c^2 + m^2c^2\)", r"\(E^2 = pc^2 + m^2c^2\)"),
  ["B"],
  p(r"\(\frac{E}{c} = p\)",
    r"\(E = pc \Rightarrow E = mc^2\)",
    r"\(E^2 = p^2c^2 + m^2c^4\) is dimensionally correct",
    "Option (2) is correct Ans."))

q(33, "Thermal Properties of Matter",
  p(r"The temperature of a body in air falls from \(40^\circ\)C to \(24^\circ\)C in 4 minutes. The temperature of the air is \(16^\circ\)C. The temperature of the body in the next 4 minutes will be:"),
  opts(r"\(\frac{28}{3}\,^\circ\)C", r"\(\frac{42}{3}\,^\circ\)C", r"\(\frac{14}{3}\,^\circ\)C", r"\(\frac{56}{3}\,^\circ\)C"),
  ["D"],
  p("Newton's law of cooling",
    r"\(\frac{40 - 24}{4} = K\left(\frac{40 + 24}{2} - 16\right)\)",
    r"\(\frac{24 - t}{4} = K\left(\frac{24 + t}{2} - 16\right)\)",
    r"\(\frac{16}{24 - t} = \frac{16}{\left(\frac{24 + t}{2} - 16\right)}\)",
    r"\(24 - t = \frac{24 + t}{2} - 16\)",
    r"\(48 - 2t = 24 + t - 32\)",
    r"\(24 = 3t - 32\)",
    r"\(56 = 3t\)",
    r"\(t = \frac{56}{3}\,^\circ\)C"))

at(6)

q(34, "Oscillations",
  p(r"A particle oscillates along the x-axis according to the law, \(x(t) = x_0\sin^2\left(\frac{t}{2}\right)\) where \(x_0 = 1\) m. The kinetic energy (K) of the particle as function of x is correctly represented by the graph"),
  opts(img(34, 6, (200, 200, 445, 385), "K against x: two concave-up branches meeting in a cusp at x = 1/2, zero at x = 0 and x = 1"),
       img(34, 6, (635, 200, 880, 385), "K against x: smooth hump, zero at x = 0 and x = 1, maximum at x = 1/2"),
       img(34, 6, (200, 390, 445, 580), "K against x: two branches falling to zero in a cusp at x = 1/2"),
       img(34, 6, (635, 390, 880, 580), "K against x: U-shaped curve with minimum zero at x = 1/2")),
  ["B"],
  p(r"\(x = x_0\sin^2\frac{t}{2}\)",
    r"\(\sin\frac{t}{2} = \sqrt{\frac{x}{x_0}}\)",
    r"\(\cos\frac{t}{2} = \sqrt{1 - \frac{x}{x_0}}\)",
    r"\(V = \frac{dx}{dt} = x_0 \cdot \frac{1}{2} \cdot 2\sin\frac{t}{2}\cos\frac{t}{2} = x_0\sin\frac{t}{2}\cos\frac{t}{2}\)",
    r"\(V = x_0\sqrt{\frac{x}{x_0}}\sqrt{1 - \frac{x}{x_0}}\)",
    r"\(K = \frac{1}{2}mV^2\)",
    r"\(K = \frac{1}{2}mx_0^2\frac{x}{x_0}\left(1 - \frac{x}{x_0}\right)\)",
    r"\(K = \frac{1}{2}mx(x_0 - x)\)",
    r"\(K = \frac{1}{2}m(x)(1 - x)\)",
    img(34, 6, (195, 1165, 400, 1340), "K against x: parabola with zeros at 0 and 1 and maximum at 1/2"),
    "Option (2) is correct"))

at(7)

q(35, "Electromagnetic Waves",
  p(r"Arrange the following in the ascending order of wavelength \((\lambda)\) :",
    r"(A) Microwaves \((\lambda_1)\)<br>(B) Ultraviolet rays \((\lambda_2)\)<br>(C) Infrared rays \((\lambda_3)\)<br>(D) X-rays \((\lambda_4)\)",
    "Choose the most appropriate answer from the options given below:"),
  opts(r"\(\lambda_3 \lt \lambda_4 \lt \lambda_2 \lt \lambda_1\)", r"\(\lambda_4 \lt \lambda_2 \lt \lambda_3 \lt \lambda_1\)",
       r"\(\lambda_4 \lt \lambda_3 \lt \lambda_2 \lt \lambda_1\)", r"\(\lambda_4 \lt \lambda_3 \lt \lambda_1 \lt \lambda_2\)"),
  ["B"],
  p(r"\(\lambda_{\text{X-Ray}} \lt \lambda_{\text{UV Rays}} \lt \lambda_{\text{Infrared}} \lt \lambda_{\text{micro}}\)",
    r"\(\lambda_4 \lt \lambda_2 \lt \lambda_3 \lt \lambda_1\)",
    "Option (2) is correct"))

q(36, "Thermodynamics",
  p("Given below are two statements. One is labelled as Assertion (A) and the other is labelled as Reason (R).",
    "<strong>Assertion (A)</strong> : In an insulated container, a gas is adiabatically shrunk to half of its initial volume. The temperature of the gas decreases.",
    "<strong>Reason (R)</strong> : Free expansion of an ideal gas is an irreversible and an adiabatic process.",
    "In the light of the above statements, choose the correct answer from the options given below"),
  opts("Both <strong>(A)</strong> and <strong>(R)</strong> are true but <strong>(R)</strong> is NOT the correct explanation of <strong>(A)</strong>",
       "<strong>(A)</strong> is false but <strong>(R)</strong> is true",
       "Both <strong>(A)</strong> and <strong>(R)</strong> are true and <strong>(R)</strong> is the correct explanation of <strong>(A)</strong>",
       "<strong>(A)</strong> is true but <strong>(R)</strong> is false"),
  ["B"],
  p("V decreases then temperature increases in adiabatic process while free expansion is irreversible",
    r"\(\therefore\) (A) is false and (R) is true."))

q(37, "Wave Optics",
  p("Young's double slit interference apparatus is immersed in a liquid of refractive index 1.44. It has slit separation of 1.5 mm. The slits are illuminated by a parallel beam of light whose wavelength in air is 690 nm. The fringe-width on a screen placed behind the plane of slits at a distance of 0.72 m, will be :"),
  opts("0.46 mm", "0.23 mm", "0.63 mm", "0.33 mm"),
  ["B"],
  p(r"\(\beta = \frac{\lambda D}{\mu d} = \frac{690 \times 10^{-9} \times 0.72}{1.5 \times 10^{-3} \times 1.44}\)",
    r"\(= \frac{690}{1.5} \times 10^{-6} \times \frac{1}{2}\)",
    r"\(= 230 \times 10^{-6}\)",
    r"\(= 0.23\) mm",
    "Option (2) is correct"))

at(8)

q(38, "Wave Optics",
  p(r"In a Young's double slit experiment, three polarizers are kept as shown in the figure. The transmission axes of \(P_1\) and \(P_2\) are orthogonal to each other. The polarizer \(P_3\) covers both the slits with its transmission axis at \(45^\circ\) to those of \(P_1\) and \(P_2\). An unpolarised light of wavelength \(\lambda\) and intensity \(I_0\) is incident on \(P_1\) and \(P_2\). The intensity at a point after \(P_3\) where the path difference between the light waves from \(s_1\) and \(s_2\) is \(\frac{\lambda}{3}\), is",
    img(38, 8, (515, 265, 705, 495), "light of intensity I0 falling on polarizers P1 and P2 in front of slits s1 and s2, with polarizer P3 covering both slits")),
  opts(r"\(\frac{I_0}{3}\)", r"\(I_0\)", r"\(\frac{I_0}{2}\)", r"\(\frac{I_0}{4}\)"),
  ["D"],
  p(r"\(I_1 = \frac{I_0}{2}\cos^2 45^\circ = \frac{I_0}{4}\)",
    r"\(I_2 = \frac{I_0}{2}\cos^2 45^\circ = \frac{I_0}{4}\)",
    r"\(\Delta\phi = \frac{2\pi}{\lambda} \cdot \frac{\lambda}{3} = \frac{2\pi}{3}\)",
    r"\(\therefore I = I_1 + I_2 + 2\sqrt{I_1 I_2}\cos\Delta\phi\)",
    r"\(= \frac{I_0}{4} + \frac{I_0}{4} + 2\left(\frac{I_0}{4}\right)\cos\left(\frac{2\pi}{3}\right)\)",
    r"\(= \frac{I_0}{2}\left(1 - \frac{1}{2}\right)\)",
    r"\(= \frac{I_0}{4}\)"),
  status="NEEDS_REVIEW",
  note="The key (I0/4) assumes the light from the two slits interferes. Light through orthogonal polarizers P1 and P2 comes from the two independent polarisation components of unpolarised light, which are incoherent, so strictly there is no interference and the intensity would be I0/2 (option 3). Check against NTA's final key.")

q(39, "Dual Nature of Radiation and Matter",
  p(r"In a photoelectric effect, the stopping potential \((V_0)\) v/s frequency \((\nu)\) curve is plotted.",
    r"(h is the Planck's constant and \(\phi_0\) is work function of metal)",
    r"(A) \(V_0\) v/s \(\nu\) linear.<br>(B) The slope of \(V_0\) v/s \(\nu\) curve \(= \frac{\phi_0}{h}\)<br>(C) h constant is related to the slope of \(V_0\) v/s \(\nu\) line.<br>(D) The value of electric charge of electron is not required to determine h using the \(V_0\) v/s \(\nu\) curve.<br>(E) The work function can be estimated without knowing the value of h.",
    "Choose the correct answer from the options given below:"),
  opts("(D) and (E) only", "(C) and (D) only", "(A), (C) and (E) only", "(A), (B) and (C) only"),
  ["C"],
  p(r"\(h\nu = h\nu_0 + eV_0\)",
    r"\(\nu = \nu_0 + \frac{e}{h}V_0\)",
    "A, C, E correct. Option (3) is correct"))

at(9)

q(40, "Thermodynamics",
  p("The magnitude of heat exchanged by a system for the given cyclic process ABCA (as shown in figure) is (in SI unit) :",
    img(40, 9, (420, 300, 760, 575), "circle on a graph with V (in cc) on the horizontal axis: B at the top (400), D at the bottom (200), C at the left (V = 200) and A at the right (V = 400); the cycle goes A to B to C along the arc and back from C to A along the horizontal diameter")),
  opts(r"\(10\pi\)", "zero", r"\(5\pi\)", r"\(40\pi\)"),
  ["C"],
  p(r"\(W = \frac{\pi}{2}(100\ \text{kPa})\left(\frac{200}{2}\ \text{cc}\right) = |\Delta Q|\)",
    r"\(= \frac{50}{2}\pi \times 10^3 \times 200 \times 10^{-6}\)",
    r"\(= \frac{10}{2}\pi\)",
    r"\(= 5\pi\)",
    "Option (3) is correct"),
  note="The label of the vertical axis is not legible in the source; the solution treats it as pressure in kPa.")

q(41, "Ray Optics and Optical Instruments",
  p(r"A photograph of a landscape is captured by a drone camera at a height of 18 km. The size of the camera film is 2 cm \(\times\) 2 cm and the area of the landscape photographed is 400 km\(^2\). The focal length of the lens in the drone camera is:"),
  opts("2.8 cm", "2.5 cm", "0.9 cm", "1.8 cm"),
  ["D"],
  p(r"\(L^2 = 400\), \(L = 20\) km",
    r"\(\frac{18}{L} = \frac{f}{2}\)",
    r"\(\frac{18}{20} = \frac{f}{2}\)",
    r"\(f = 1.8\) cm",
    "Option (4) is correct"))

at(10)

q(42, "Moving Charges and Magnetism",
  p("A long straight wire of a circular cross-section with radius 'a' carries a steady current I. The current I is uniformly distributed across this cross-section. The plot of magnitude of magnetic field B with distance r from the centre of the wire is given by"),
  opts(img(42, 10, (200, 195, 460, 375), "B constant up to r = a, then decreasing"),
       img(42, 10, (705, 195, 950, 385), "B zero up to r = a, then jumping up and decreasing"),
       img(42, 10, (210, 395, 480, 590), "B decreasing from B0 at r = 0, reaching B0/e at r = a"),
       img(42, 10, (705, 390, 965, 580), "B rising linearly from zero up to r = a, then decreasing")),
  ["D"],
  p(img(42, 10, (175, 675, 430, 830), "B rising linearly up to r = a, then decreasing"),
    "Option (4) is correct"))

q(43, "Moving Charges and Magnetism",
  p(img(43, 10, (185, 915, 440, 1146), "ring of N equally spaced charges rotating with angular velocity ω about its axis; a large Amperian loop B encloses the whole ring cross-section and a small loop A encircles a small segment of the ring"),
    r"N equally spaced charges each of value q, are placed on a circle of radius R. The circle rotates about its axis with an angular velocity \(\omega\) as shown in the figure. A bigger Amperian loop B encloses the whole circle where as a smaller Amperian loop A encloses a small segment. The difference between enclosed currents, \(I_A - I_B\), for the given Amperian loops is"),
  opts(r"\(\frac{2\pi}{N}q\omega\)", r"\(\frac{N}{\pi}q\omega\)", r"\(\frac{N}{2\pi}q\omega\)", r"\(\frac{N^2}{2\pi}q\omega\)"),
  ["C"],
  p(r"\(I_{A_{in}} = \frac{Nq}{T} = \frac{Nq}{2\pi/\omega} = \frac{Nq\omega}{2\pi}\)",
    r"\(I_{B_{in}} = 0\)",
    r"\(\therefore I_A - I_B = \frac{Nq\omega}{2\pi}\)",
    "Option (3) is correct"))

at(11)

q(44, "Moving Charges and Magnetism",
  p("Given below are two statements. One is labelled as <strong>Assertion (A)</strong> and the other is labelled as <strong>Reason (R)</strong>.",
    "<strong>Assertion (A):</strong> A electron in a certain region of uniform magnetic field is moving with constant velocity in a straight line path.",
    "<strong>Reason (R):</strong> The magnetic field in that region is along the direction of velocity of the electron.",
    "In the light of the above statements, choose the correct answer from the options given below:"),
  opts("Both <strong>(A)</strong> and <strong>(R)</strong> are true and <strong>(R)</strong> is the correct explanation of <strong>(A)</strong>",
       "<strong>(A)</strong> is true but <strong>(R)</strong> is false",
       "<strong>(A)</strong> is false but <strong>(R)</strong> is true",
       "Both <strong>(A)</strong> and <strong>(R)</strong> are true but <strong>(R)</strong> is NOT the correct explanation of <strong>(A)</strong>"),
  ["A"], None)

q(45, "System of Particles and Rotational Motion",
  p(r"A solid sphere and a hollow sphere of the same mass and of same radius are rolled on an inclined plane. Let the time taken to reach the bottom by the solid sphere and the hollow sphere be \(t_1\) and \(t_2\) respectively, then"),
  opts(r"\(t_1 = t_2\)", r"\(t_1 \lt t_2\)", r"\(t_1 \gt t_2\)", r"\(t_1 = 2t_2\)"),
  ["B"],
  p(r"\(I_{\text{hollow}} \gt I_{\text{Solid}}\)",
    r"\(\therefore\) Friction required for rolling is more for hollow sphere",
    r"\(\therefore a_{\text{hollow sphere}} \lt a_{\text{solid sphere}}\)",
    r"\(t_{\text{hollow sphere}} \gt t_{\text{solid sphere}}\)",
    r"\(t_2 \gt t_1\)",
    r"\(t_1 \lt t_2\)",
    "Option (2) is correct"))

q(46, "Gravitation",
  p("Acceleration due to gravity on the surface of earth is 'g'. If the diameter of earth is reduced to one third of its original value and mass remains unchanged, then the acceleration due to gravity on the surface of the earth is ______ g."),
  [], {"value": 9, "tolerance": 0},
  p(r"\(g = \frac{GM}{R^2}\)",
    r"\(g' = \frac{GM}{\left(R/3\right)^2} = \frac{9GM}{R^2} = 9g\)"))

at(12)

q(47, "Dual Nature of Radiation and Matter",
  p(r"The ratio of the power of a light source \(S_1\) to that the light source \(S_2\) is 2. \(S_1\) is emitting \(2 \times 10^{15}\) photons per second at 600 nm. If the wavelength of the source \(S_2\) is 300 nm, then the number of photons per second emitted by \(S_2\) is ______ \(\times 10^{14}\)."),
  [], {"value": 5, "tolerance": 0},
  p(r"\(P = n\left(\frac{hc}{\lambda}\right)\)",
    r"\(\frac{P_1}{P_2} = \frac{n_1}{n_2}\frac{\lambda_2}{\lambda_1}\)",
    r"\(2 = \frac{2 \times 10^{15}}{n_2} \times \frac{300}{600}\)",
    r"\(n_2 = \frac{1}{2} \times 10^{15} = 5 \times 10^{14}\)"))

q(48, "Moving Charges and Magnetism",
  p(r"A tightly wound long solenoid carries a current of 1.5 A. An electron is executing uniform circular motion inside the solenoid with a time period of 75 ns. The number of turns per metre in the solenoid is ______. [Take mass of electron \(m_e = 9 \times 10^{-31}\) kg, charge of electron \(|q_e| = 1.6 \times 10^{-19}\) C, \(\mu_0 = 4\pi \times 10^{-7}\ \frac{\text{N}}{\text{A}^2}\), 1 ns \(= 10^{-9}\) s]"),
  [], {"value": 250, "tolerance": 0},
  p(r"\(T = \frac{2\pi m}{qB}\)",
    r"\(T = \frac{2\pi m}{q\mu_0 ni}\)",
    r"\(n = \frac{2\pi m}{\mu_0 qiT}\)",
    r"\(= \frac{2\pi \times 9 \times 10^{-31}}{4\pi \times 10^{-7} \times 1.6 \times 10^{-19} \times 1.5 \times 75 \times 10^{-9}}\)",
    r"\(= \frac{9 \times 10^{-31+7+19+9}}{2 \times 1.6 \times 1.5 \times 75}\)",
    r"\(= \frac{9 \times 10^4}{360}\)",
    r"\(= \frac{1}{40} \times 10000\)",
    r"\(= \frac{1000}{4} = 250\)"))

q(49, "Mechanical Properties of Solids",
  p(r"The increase in pressure required to decrease the volume of a water sample by 0.2% is \(P \times 10^5\) Nm\(^{-2}\). Bulk modulus of water is \(2.15 \times 10^9\) Nm\(^{-2}\). The value of P is ______."),
  [], {"value": 43, "tolerance": 0},
  p(r"\(B = \frac{dp}{-\left(\frac{\Delta v}{v}\right)}\)",
    r"\(\Delta p = -B\frac{\Delta v}{v}\)",
    r"\(= -2.15 \times 10^9 \times (-0.002)\)",
    r"\(= 4.3 \times 10^6\)",
    r"\(= 43 \times 10^5\) N/m\(^2\)",
    r"\(\therefore P = 43\)"))

at(13)

q(50, "Laws of Motion",
  p(img(50, 13, (195, 410, 335, 555), "conical pendulum: string of length L making angle θ with the vertical, tension T, mass moving in a horizontal circle of radius R"),
    r"A string of length L is fixed at one end and carries a mass of M at the other end. The mass makes \(\left(\frac{3}{\pi}\right)\) rotations per second about the vertical axis passing through end of the string as shown. The tension in the string is ______ ML."),
  [], {"value": 36, "tolerance": 0},
  p(r"\(T = 2\pi\sqrt{\frac{L\cos\theta}{g}}\)",
    r"\(\frac{\pi}{3} = 2\pi\sqrt{\frac{L\cos\theta}{g}}\)",
    r"\(\frac{1}{6} = \sqrt{\frac{L\cos\theta}{g}}\)",
    r"\(\frac{1}{36} = \frac{L\cos\theta}{g}\)",
    r"\(\cos\theta = \frac{g}{36L}\)",
    r"\(T\cos\theta = mg\)",
    r"\(T = \frac{mg}{\cos\theta} = \frac{Mg(36L)}{g} = 36\,ML\)"))

paper.save()
