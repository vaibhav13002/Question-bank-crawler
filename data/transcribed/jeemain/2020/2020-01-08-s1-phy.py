"""8 Jan 2020 Shift 1, Physics (Q1-Q25), from Vedantu's whole-paper PDF (physics is pages 1-8, answer key page 20, solutions pages 21-26)."""
from transcribe.kit import Paper, opts, p

paper = Paper("2020-01-08-s1-phy")
q, img, at = paper.q, paper.img, paper.at

KEYNOTE = ("The printed answer key gives option {k}, but the printed solution (and the working) gives option {s}; "
           "the key letters in this paper often do not match the options as printed. Transcribed with the solution's answer.")

at(1)

q(1, "System of Particles and Rotational Motion",
  p(r"Consider a uniform rod of mass \(M = 4m\) and length \(l\) pivoted about its centre. A mass \(m\) moving with velocity \(v\) making angle \(\theta = \frac{\pi}{4}\) to the rod's long axis collides with one end of the rod and sticks to it. The angular speed of the rod - mass system just after the collision is:"),
  opts(r"\(\frac{4}{7}\frac{v}{l}\)", r"\(\frac{3\sqrt{2}}{7}\frac{v}{l}\)", r"\(\frac{3}{7}\frac{v}{l}\)", r"\(\frac{3}{7\sqrt{2}}\frac{v}{l}\)"),
  ["B"],
  p(img(1, 21, (140, 320, 590, 570), "a horizontal rod of mass 4m and length l pivoted at its centre O, with the particle of mass m approaching the right end along a line at 45 degrees to the rod; the component of its velocity v over root 2 is shown perpendicular to the rod"),
    r"\(L_{Oi} = L_{Of}\)",
    r"\(\omega = \frac{6v}{7\sqrt{2}\,l} = \frac{3\sqrt{2}\,v}{7l}\)"),
  key='Verified on review (printed key: option (a))',
  note='The printed key gives (a), but conserving angular momentum about the pivot, m(v/√2)(l/2) = (4ml²/12 + ml²/4)ω = (7ml²/12)ω, gives ω = 3√2v/(7l), option (b), as in the printed solution.')

q(2, "Electromagnetic Induction",
  p(r"At time \(t = 0\) magnetic field of 1000 Gauss is passing perpendicularly through the area defined by the closed loop shown in the figure. If the magnetic field reduces linearly to 500 Gauss, in the next 5 s, then induced EMF in the loop is",
    img(2, 1, (140, 860, 520, 1045), "a closed loop 16 cm wide and 4 cm high, with a triangular notch 2 cm deep pushed in from the middle of both the left and right sides")),
  opts(r"\(28\ \mu\text{V}\)", r"\(36\ \mu\text{V}\)", r"\(48\ \mu\text{V}\)", r"\(56\ \mu\text{V}\)"),
  ["D"],
  p(r"\(\varepsilon = \left|-\frac{d\varphi}{dt}\right| = \left|-\frac{A\,dB}{dt}\right|\)",
    r"\(= 56 \times \frac{500}{5} \times 10^{-8} = 56 \times 10^{-6}\ \text{V}\)"))

q(3, "Moving Charges and Magnetism",
  p(r"Proton with kinetic energy of 1 MeV moves from south to north. It gets an acceleration of \(10^{12}\ \text{m/s}^2\) by an applied magnetic field (west to east). The value of magnetic field: (Rest mass of proton is \(1.6 \times 10^{-27}\) kg)"),
  opts("7.1 mT", "71 mT", "0.71 mT", "0.071 mT"),
  ["C"],
  p(img(3, 21, (140, 985, 460, 1250), "a proton moving north (upward) with E = 1 MeV, with the magnetic field B drawn as horizontal arrows pointing from west to east"),
    r"\(\because\ \text{K.E} = 1.6 \times 10^{-13} = \frac{1}{2} \times 1.6 \times 10^{-27} v^2\)",
    r"\(v = \sqrt{2} \times 10^7\ \text{m/s}\)",
    r"\(\therefore\ Bqv = ma\)",
    r"\(B = \frac{1.6 \times 10^{-27} \times 10^{12}}{1.6 \times 10^{-19} \times \sqrt{2} \times 10^7}\)",
    "So, 0.71 mT"))

at(2)

q(4, "Electric Charges and Fields",
  p(r"In finding the electric field using Gauss law the formula \(|\vec{E}| = \frac{Q_{in}}{\varepsilon_0 |A|}\) is applicable. In the formula \(\epsilon_0\) is permittivity of free space, A is the area of Gaussian surface and qenc is charge enclosed by the Gaussian surface. This equation can be used in which of the following situation?"),
  opts("Only when the Gaussian surface is an equipotential surface.",
       r"Only when \(|\vec{E}|\) = constant on the surface.",
       r"Only when the Gaussian surface is an equipotential surface and \(|\vec{E}|\) is constant of the surface",
       "For any choice of Gaussian surface"),
  ["C"],
  p("Magnitude of electric field is constant &amp; the surface is equipotential"),
  key='Verified on review (printed key: option (a))',
  note='The printed key gives (a), but |E| = Q/(ε0 A) needs the field to be normal to the surface everywhere (an equipotential surface) and of constant magnitude on it, which is option (c), as the printed solution says. The field symbol missing from options (b) and (c) in the PDF is read as |E|.')

q(5, "Electrostatic Potential and Capacitance",
  p(r"Effective capacitance of parallel combination of two capacitors \(C_1\) and \(C_2\) is 10 \(\mu\)F. When these capacitors are individually connected to a voltage source of 1 V, the energy stored in the capacitor \(C_2\) is 4 times that of \(C_1\). If these capacitors are connected in series, their effective capacitance will be"),
  opts(r"\(4.2\ \mu\text{F}\)", r"\(8.4\ \mu\text{F}\)", r"\(3.2\ \mu\text{F}\)", r"\(1.6\ \mu\text{F}\)"),
  ["D"],
  p(r"Given \(C_1 + C_2 = 10\ \mu\text{F}\) ... (1)",
    r"\(4\left(\frac{1}{2}C_1 V^2\right) = \frac{1}{2}C_2 V^2\)",
    "From equation (1) and (2)",
    r"\(C_1 = 2\ \mu\text{F}\)",
    r"\(C_2 = 8\ \mu\text{F}\)",
    "In series",
    r"\(C_{eq} = \frac{C_1 C_2}{C_1 + C_2} = 1.6\ \mu\text{F}\)"))

q(6, "Gravitation",
  p(r"Consider two solid spheres of radii \(R_1 = 1\) m, \(R_2 = 2\) m and masses \(M_1\) and \(M_2\), respectively. The gravitational field due to sphere 1 and 2 are shown. The value of \(M_1/M_2\) is",
    img(6, 2, (140, 920, 410, 1075), "graph of gravitational field E against radius R: curve (1) rises linearly to a peak of 2 at R = 1 and then falls away; curve (2) rises linearly to a peak of 3 at R = 2 and then falls away")),
  opts(r"\(\frac{2}{3}\)", r"\(\frac{1}{3}\)", r"\(\frac{1}{2}\)", r"\(\frac{1}{6}\)"),
  ["D"],
  p(r"\(3 = \frac{Gm_2}{2^2}\)",
    r"\(2 = \frac{Gm_1}{1^2}\)",
    r"\(\frac{m_1}{m_2} = \frac{1}{6}\)"),
  key='Verified on review (printed key: option (b))',
  note='The printed key gives (b), but the field peaks at the surface: GM1/1² = 2 and GM2/2² = 3, so M1/M2 = 2/12 = 1/6, option (d), as in the printed solution.')

q(7, "Mechanical Properties of Fluids",
  p(r"A leak proof cylinder of length 1 m, made of a metal which has very low coefficient of expansion is floating vertically in water at \(0^\circ\)C such that its height above the water surface is 20 cm. When the temperature of water is increased to \(4^\circ\)C, the height of the cylinder above the water surface becomes 21 cm. The density of water at \(T = 4^\circ\)C, relative to the density at \(T = 0^\circ\)C is close to"),
  opts("1.03", "1.04", "1.26", "1.01"),
  ["D"],
  p(img(7, 22, (130, 985, 490, 1340), "a cylinder floating vertically in water at 0 degrees C with 20 cm above the surface, and the same cylinder in water at 4 degrees C with 21 cm above the surface"),
    r"\(mg = A(80)\rho_{0^\circ c}\, g\)",
    r"\(mg = A(79)\rho_{4^\circ c}\, g\)",
    r"\(\frac{\rho_{4^\circ c}}{\rho_{0^\circ c}} = \frac{80}{79} = 1.01\)"))

at(3)

q(8, "Ray Optics and Optical Instruments",
  p("The magnifying power of a telescope with tube length 60 cm is 5. What is the focal length of its eye piece?"),
  opts("40 cm", "20 cm", "10 cm", "30 cm"),
  ["C"],
  p(r"\(m = \frac{f_0}{f_e}\)",
    r"\(f_0 = 5 f_e\)",
    r"\(f_0 + f_e = 60\)",
    r"\(f_e = 10\)"),
  key='Verified on review (printed key: option (b))',
  note='The printed key gives (b), but for normal adjustment f0 + fe = 60 cm and f0/fe = 5 give fe = 10 cm, option (c), as in the printed solution.')

q(9, "Laws of Motion",
  p(r"A particle of mass m is fixed to one end of a light spring having force constant k and unstretched length \(l\). The other ends is fixed. The system is given an angular speed \(\omega\) about the fixed end of the spring such that it rotates in a circle in gravity free space. Then the stretch in the spring is"),
  opts(r"\(\frac{ml\omega^2}{k + m\omega}\)", r"\(\frac{ml\omega^2}{k + m\omega^2}\)", r"\(\frac{ml\omega^2}{k - m\omega^2}\)", r"\(\frac{ml\omega^2}{k - \omega m}\)"),
  ["C"],
  p(img(9, 23, (140, 430, 505, 540), "a spring of force constant k and length l attached at one end to a vertical axis rotating with angular speed omega and at the other end to a block of mass m"),
    r"\(m\omega^2(l + x) = kx\)",
    r"\(x = \frac{lm\omega^2}{k - m\omega^2}\)"),
  key='Verified on review (printed key: option (d))',
  note='The printed key gives (d), but kx = mω²(l + x) gives x = mlω²/(k − mω²), option (c), as in the printed solution. Option (d) as printed has ωm instead of mω².')

q(10, "Atoms",
  p(r"The graph which depicts and results of Rutherford gold foil experiment with \(\alpha\)-particles is",
    r"\(\theta\) - Scattering angle",
    r"Y: Number of scattered \(\alpha\)-particles detected",
    "(Plots are schematic and not to scale)"),
  opts(img(10, 3, (140, 1354, 300, 1500), "graph of Y against the scattering angle theta from 0 to pi: a curve falling steeply from a high value near theta = 0 and flattening towards zero at large angles"),
       img(10, 4, (140, 190, 290, 300), "graph of Y against theta from 0 to pi: a curve rising from zero at theta = 0 and levelling off at large angles"),
       img(10, 4, (140, 330, 300, 480), "graph of Y against theta from 0 to pi: a straight line falling from the top left to zero at theta = pi"),
       img(10, 4, (140, 515, 300, 670), "graph of Y against theta from 0 to pi: a curve rising from zero to a maximum in the middle and falling back to zero at theta = pi")),
  ["A"],
  p(r"Rutherford gold foil experiment with \(\alpha\)-particles",
    r"\(N \propto \frac{1}{\sin^4\left(\frac{\theta}{2}\right)}\)"))

at(4)

q(11, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p("Boolean relation at the output stage-Y for the following circuit is",
    img(11, 4, (140, 732, 600, 870), "circuit: switches A and B each in series with a diode, in parallel, feeding a junction connected through a resistor to earth and to the base of a transistor whose collector is connected to +5 V and gives Output-Y, the emitter earthed; a 5 V battery supplies the switches")),
  opts(r"\(\overline{A} + \overline{B}\)", r"\(\overline{A}.\overline{B}\)", r"\(A.B\)", r"\(A + B\)"),
  ["B"],
  p("First part of figure shown is OR gate and Second part of figure shown is NOT gate",
    r"\(Y_p\) = OR + NOT = NOR",
    r"\(Y = \overline{A + B} = \overline{A}.\overline{B}\)"),
  key='Verified on review (printed key: option (d))',
  note='The printed key gives (d), but the two diodes form an OR gate driving a transistor inverter, so Y = NOT(A + B) = Ā·B̄, option (b), as in the printed solution.')

q(12, "Dual Nature of Radiation and Matter",
  p(r"When photon of energy 4.0 eV strikes the surface of a metal A, the ejected photoelectrons have maximum kinetic energy \(T_A\) eV and de-Broglie wavelength \(\lambda_A\). The maximum kinetic energy of photoelectrons liberated from another metal B by photon of energy 4.50 eV is \(T_B = (T_A - 1.5)\)eV. If the de-Broglie wavelength of these photoelectrons \(\lambda_B = 2\lambda_A\), then the work function of metal B is"),
  opts("2 eV", "3 eV", "1.5 eV", "4 eV"),
  ["A", "B", "C", "D"],
  p(r"\(\lambda = \frac{h}{\sqrt{2(KE)m_e}} \Rightarrow \lambda \propto \frac{1}{\sqrt{KE}}\)",
    r"\(\therefore\ KE_B = 2 - 1.5 = 0.5\ \text{eV}\)",
    r"\(\phi_B = 4.5 - 0.5 = 4\ \text{eV}\)"),
  status="BONUS",
  note="The answer key marks this question \"Bonus\", so marks are given to all. The printed solution works to 4 eV, option (d).")

q(13, "Electromagnetic Waves",
  p("The critical angle of a medium for a specific wavelength, if the medium has relative permittivity 3 and relative permeability 4/3 for this wavelength, will be"),
  opts(r"\(15^\circ\)", r"\(30^\circ\)", r"\(60^\circ\)", r"\(45^\circ\)"),
  ["B"],
  p(r"\(V = \frac{1}{\sqrt{\mu\varepsilon}}\)",
    r"\(\sin c = \frac{1}{2}\)",
    r"\(c = 30^\circ\)"))

at(5)

q(14, "Mechanical Properties of Fluids",
  p(r"Consider a solid sphere of radius R and mass density \(\rho(r) = \rho_0\left(1 - \frac{r^2}{R^2}\right),\ 0 \lt r \leq R\). The minimum density of a liquid in which it will float is"),
  opts(r"\(\frac{\rho_0}{3}\)", r"\(\frac{2\rho_0}{3}\)", r"\(\frac{\rho_0}{5}\)", r"\(\frac{2\rho_0}{5}\)"),
  ["D"],
  p(r"\(\rho = \rho_0\left(1 - \frac{r^2}{R^2}\right)\quad 0 \lt r \leq R\)",
    r"\(mg = B\)",
    r"\(\int_0^R \rho_0 4\pi\left(r^2 - \frac{r^4}{R^2}\right)dr = \rho_0 4\pi\left(\frac{r^3}{3} - \frac{r^5}{5R^2}\right)_0^R = \rho_L \frac{4}{3}\pi R^3,\ \frac{2}{5}\rho_0 = \rho_L\)"),
  key='Verified on review (printed key: option (a))',
  note='The printed key gives (a), but the sphere just floats when the liquid density equals its average density, ∫ρ0(1 − r²/R²)4πr²dr / (4πR³/3) = 2ρ0/5, option (d), as in the printed solution.')

q(15, "Electric Charges and Fields",
  p(r"Three charged particles A, B and C with charges \(-4q\), \(2q\) and \(-2q\) are present on the circumference of a circle of radius d. The charged particles A, C and centre O of the circle formed an equilateral triangle as shown in figure. Electric field at O along x-direction is:",
    img(15, 5, (140, 870, 290, 1020), "a circle of radius d with centre O and x and y axes; A (charge -4q) on the circle above the x-axis at 30 degrees, C (charge -2q) below the x-axis at 30 degrees, and B (charge 2q) in the upper left at 150 degrees from the positive x-axis")),
  opts(r"\(\frac{\sqrt{3}q}{\pi\varepsilon_0 d^2}\)", r"\(\frac{\sqrt{3}q}{4\pi\varepsilon_0 d^2}\)", r"\(\frac{3\sqrt{3}q}{4\pi\varepsilon_0 d^2}\)", r"\(\frac{2\sqrt{3}q}{\pi\varepsilon_0 d^2}\)"),
  ["A"],
  p(r"\(E_{net} = \frac{4kq}{d^2} \times 2\cos 30^\circ = \frac{q\sqrt{3}}{\pi\varepsilon_0 d^2}\)"),
  key='Verified on review (printed key: option (c))',
  note='The printed key gives (c). With A (−4q) at 30°, C (−2q) at −30° and B (2q) at 150° (diametrically opposite C), the x-components at O add to (4 + 2 + 2)kq/d² × cos 30° = √3q/(πε0d²) and the y-components cancel, option (a), as in the printed solution.')

q(16, "Units and Measurement",
  p(r"The dimension of stopping potential \(V_0\) in photoelectric effect in units of Planck's constant 'h', speed of light 'c' and Gravitational constant 'G' and ampere A is"),
  opts(r"\(h^{-2/3}c^{-1/3}G^{4/3}A^{-1}\)", r"\(h^{2/3}G^{5/3}c^{1/3}A^{-1}\)", r"\(h^{1/3}G^{2/3}c^{1/3}A^{-1}\)", r"\(h^{2/3}G^{3/2}c^{1/3}A^{-1}\)"),
  ["A", "B", "C", "D"],
  p(r"\(V = K(h)^a (I)^b (G)^c (C)^d\)",
    r"\(ML^2T^{-3}A^{-1} = (ML^2T^{-1})^a (A)^b (M^{-1}L^3T^{-2})^c (LT^{-1})^d\)",
    r"\(ML^2T^{-3}A^{-1} = M^{a-c}L^{2a+3c+d}T^{-a-2c-d}A^b\)",
    r"\(a - c = 1\) ............(1)",
    r"\(2a + 3c + d = 2\) ............(2)",
    r"\(-a - 2c - d = -3\) ............(3)",
    r"\(b = -1\) ............(4)",
    r"\(c = -1\)",
    r"\(a = 0\)",
    r"\(d = 5,\ b = -1\)",
    r"\(V = K(h)^0 (I)^{-1}(G)^{-1}(C)^5\)"),
  status="BONUS",
  key='Bonus on review (printed key: option (a); no option is dimensionally correct)',
  note='Solving [V] = ML²T⁻³A⁻¹ = [h]^a[c]^b[G]^g A^−1 gives a = 0, g = −1, b = 5, i.e. V = c⁵G⁻¹A⁻¹, as the printed solution also finds; none of the four options has these dimensions (option (a), the printed key, has mass dimension −2), so all options are accepted.')

at(6)

q(17, "Current Electricity",
  p(r"The length of a potentiometer wire is 1200 cm and it carries a current of 60 mA. For a cell of emf 5 V and internal resistance of \(20\ \Omega\), the null point on it is found to be at 1000 cm. The resistance of whole wire is"),
  opts(r"\(60\ \Omega\)", r"\(120\ \Omega\)", r"\(100\ \Omega\)", r"\(80\ \Omega\)"),
  ["C"],
  p(img(17, 24, (140, 1000, 720, 1335), "potentiometer circuit: a driver cell V_P across the wire of length L = 1200 cm carrying current I = 60 mA; a 5 V cell in series with 20 ohm and a galvanometer G joined to the wire, with the null point at 1000 cm from the end"),
    r"Potential gradient \(= \frac{5}{1000} = \frac{V_P}{1200}\)",
    r"\(V_P = 6\ \text{V}\)",
    r"\(R_P = \frac{V_P}{I} = \frac{6}{60 \times 10^{-3}} = 100\ \Omega\)"),
  key='Verified on review (printed key: option (d))',
  note='The printed key gives (d), but at the null point no current flows through the cell, so the gradient is 5 V/1000 cm, the wire drop is 6 V and R = 6/0.06 = 100 Ω, option (c), as in the printed solution.')

q(18, "Thermodynamics",
  p(r"The thermodynamic cycle xyzx is shown on a V-T diagram.",
    "The P-V diagram that best describes this cycle is : (Diagrams are schematic and not to scale)",
    img(18, 6, (155, 640, 305, 800), "V-T diagram of the cycle: from x on a dashed line through the origin up to y along a straight line, then from y horizontally to the left to z, then from z vertically down to x", level=215)),
  opts(img(18, 6, (140, 865, 310, 1035), "P-V diagram: from x horizontally to the right to y, from y vertically down to z, and from z along a curve back up to x", level=215),
       img(18, 6, (140, 1070, 310, 1235), "P-V diagram: from x along a curve down to y, from y vertically up to z, and from z horizontally to the left back to x", level=215),
       img(18, 6, (140, 1268, 315, 1428), "P-V diagram: from x along a straight line down to y, from y horizontally to the left to z, and from z vertically up back to x", level=215),
       img(18, 7, (140, 140, 305, 305), "P-V diagram: from x vertically down to y, from y horizontally to the right to z, and from z along a straight line up and to the left back to x", level=215)),
  ["A"],
  None,
  key='Verified on review (printed key: option (b))',
  note='No solution is printed and the printed key gives (b). On the V-T diagram x to y lies on a line through the origin (isobaric expansion), y to z is at constant volume with falling temperature (pressure falls), and z to x is isothermal compression; only option (a) shows this cycle.')

at(7)

q(19, "System of Particles and Rotational Motion",
  p(r"The coordinates of centre of mass of a uniform flag shaped lamina (thin flat plate) of mass 4 kg. (The coordinates of the same are shown in figure) are",
    img(19, 7, (140, 400, 350, 680), "an L-shaped (flag shaped) plate with corners at (0, 0), (1, 0), (1, 2), (2, 2), (2, 3) and (0, 3)")),
  opts(r"\((1.25\ \text{m},\ 1.50\ \text{m})\)", r"\((0.75\ \text{m},\ 0.75\ \text{m})\)", r"\((0.75\ \text{m},\ 1.75\ \text{m})\)", r"\((1\ \text{m},\ 1.75\ \text{m})\)"),
  ["C"],
  p(r"\(\vec{r}_{cm} = \frac{1 \times \left(\frac{\hat{i}}{2} + \hat{j}\right) + 1 \times \left(\hat{i} + \frac{5\hat{j}}{2}\right)}{2}\)",
    r"\(\vec{r}_{cm} = \frac{3}{4}\hat{i} + \frac{7}{4}\hat{j}\)"))

q(20, "Kinetic Theory",
  p(r"The plot that depicts the behaviour of the mean free time (\(\tau\)) (time between two successive collisions for the molecules of an ideal gas, as a function of temperature (T), qualitatively, is : (Graphs are schematic and not drawn to scale)"),
  opts(img(20, 7, (140, 1030, 280, 1130), "graph of tau against T: a straight line rising to the right, starting a little away from the vertical axis"),
       img(20, 7, (140, 1180, 280, 1310), "graph of tau against T: a straight line rising to the right, starting a little away from the vertical axis"),
       img(20, 7, (140, 1345, 280, 1455), "graph of tau against T: a straight line rising to the right, starting a little away from the vertical axis"),
       img(20, 8, (140, 145, 290, 280), "graph of tau against T: a straight line falling to the right from the top near the vertical axis")),
  ["D"],
  p("The plot that depicts the behaviour of the mean free time (\\(\\tau\\)) (time between two successive collisions for the molecules of an ideal gas",
    r"\(\tau \propto \frac{1}{\sqrt{T}}\)"),
  key='Verified on review (printed key: option (c))',
  note='The printed key gives (c), but for a fixed number density the mean free path is constant and τ = λ/v̅ ∝ 1/√T, which decreases with T; options (a), (b) and (c) are printed as identical rising lines, so only (d), the falling plot, can be right, as in the printed solution.')

at(8)

q(21, "Work, Energy and Power",
  p(r"A body A, mass \(m = 0.1\) kg has an initial velocity of \(3\hat{i}\ \text{ms}^{-1}\). It collides elastically with another body, B of the same mass which has an initial velocity of \(5\hat{j}\ \text{ms}^{-1}\). After collision, A moves with a velocity \(\vec{v} = 4(\hat{i} + \hat{j})\). The energy of B after collision is written as \(x/10\) J. The value of x is ____________"),
  [],
  {"value": 1, "tolerance": 0},
  p(r"\(KE_i = KE_f\)",
    r"\(34 = 32 + v^2\)",
    r"\(KE = \frac{1}{2} \times 0.1 \times 2 = 0.1\ \text{J} = \frac{1}{10}\)",
    r"\(x = 1\)"),
  key='Verified on review (printed key: 60, which belongs to Q24)',
  note="The PDF drops part of the question: B's velocity is printed as 5î and the sentence giving A's velocity after the collision is missing, though the printed solution (34 = 32 + v²) uses both. Restored from the original paper: B's initial velocity 5ĵ and the sentence 'After collision, A moves with a velocity 4(î + ĵ)'. Energy conservation then gives v_B² = 34 − 32 = 2, so KE_B = 0.1 J and x = 1; the key's 60 is Q24's value.")

q(22, "Motion in a Plane",
  p(r"A particle is moving along the x-axis with its coordinates with time 't' given by \(x(t) = 10 + 8t - 3t^2\). Another particle is moving along the y-axis with its coordinate as a function of time given by \(y(t) = 5 - 8t^3\). At \(t = 1\) s, the speed of the second particle measured in the frame of the first particle is given as \(\sqrt{v}\). The v (in m/s) is _______"),
  [],
  {"value": 580, "tolerance": 0},
  p(r"\(X_1 = -3t^2 + 8t + 10\)",
    r"\(\vec{v}_1 = (-6t + 8)\hat{i} = 2\hat{i}\)",
    r"\(Y_2 = 5 - 8t^3\)",
    r"\(\vec{v}_2 = -24t^2\hat{j}\)",
    r"\(\sqrt{v} = |\vec{v}_2 - \vec{v}_1| = |-24\hat{j} - 2\hat{i}|\)",
    r"\(v = 580\)"),
  key='Verified on review (printed key: 106, which belongs to Q23)',
  note="The key's entries for Q21 to Q24 are shifted. At t = 1 s, v1 = 2î and v2 = −24ĵ m/s, so the relative speed squared is 4 + 576 = 580, as in the printed solution.")

q(23, "Waves",
  p(r"A one metre long (both ends open) organ pipe is kept in a gas that has double the density of air at STP. Assuming the speed of sound in air at STP is 300 m/s, the frequency difference between the fundamental and second harmonic of this pipe is __________Hz."),
  [],
  {"value": 106, "tolerance": 0.5},
  p(r"\(V = \sqrt{\frac{B}{\rho}}\)",
    r"\(\frac{V_{pipe}}{V_{air}} = \frac{\sqrt{\frac{B}{2\rho}}}{\sqrt{\frac{B}{\rho}}} = \frac{1}{\sqrt{2}}\)",
    r"\(V_{pipe} = \frac{V_{air}}{\sqrt{2}}\)",
    r"\(f_n = \frac{(n + 1)V_{pipe}}{2l}\)",
    r"\(f_1 - f_0 = \frac{V_{pipe}}{2l} = \frac{300}{2\sqrt{2}}\)",
    r"\(= 106.05\ \text{Hz}\) (If \(\sqrt{2} = 1.414\))"),
  key='Verified on review (printed key: 580, which belongs to Q22)',
  note="The key's entries for Q21 to Q24 are shifted. In the gas the speed of sound is 300/√2 m/s, and for a pipe open at both ends f2 − f1 = v/2L = 106.07 Hz; the tolerance is widened to ±0.5 so that 106 and the printed 106.05 are both accepted.")

q(24, "Ray Optics and Optical Instruments",
  p(r"A point object air is in front of the curved surface of a plano-convex lens. The radius of curvature of the curved surface is 30 cm and the refractive index of the lens material is 1.5, then the focal length of the lens (in cm) is __________"),
  [],
  {"value": 60, "tolerance": 0},
  p(r"\(\frac{1}{f} = (\mu - 1)\left(\frac{1}{R_1} - \frac{1}{R_2}\right)\)",
    r"\(R_1 = \infty\)",
    r"\(R_2 = -30\ \text{cm}\)",
    r"\(\frac{1}{f} = (1.5 - 1)\left(\frac{1}{\infty} - \frac{1}{-30}\right)\)",
    r"\(f = 60\ \text{cm}\)"),
  key='Verified on review (printed key: 1, which belongs to Q21)',
  note="The key's entries for Q21 to Q24 are shifted. For a plano-convex lens 1/f = (1.5 − 1)/30, so f = 60 cm, as in the printed solution.")

q(25, "Current Electricity",
  p(r"Four resistance of \(15\Omega\), \(12\Omega\), \(4\Omega\) and \(10\Omega\) respectively in cyclic order to form Wheatstone's network. The resistance that is to be connected in parallel with the resistance of \(10\Omega\) to balance the network is ______ \(\Omega\)"),
  [],
  {"value": 10, "tolerance": 0},
  p(img(25, 26, (140, 660, 710, 990), "Wheatstone bridge with 15 ohm and 12 ohm in the upper arms, 10 ohm and 4 ohm in the lower arms, a galvanometer G across the middle, and an extra resistance R connected in parallel with the 10 ohm resistor"),
    r"\(\frac{10R}{10 + R} \times 12 = 15 \times 4\)",
    r"\(R = 10\ \Omega\)"))

paper.save()
