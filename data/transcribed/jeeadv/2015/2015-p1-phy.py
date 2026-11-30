"""JEE Advanced 2015 Paper 1, Physics (Q1 - Q20 as printed), from the official paper, with Resonance's worked solutions.

Skipped (matrix-match grid, no options): Q19, Q20.
"""
from transcribe.kit import Paper, opts, p
paper = Paper("2015-p1-phy")
q, img, at = paper.q, paper.img, paper.at

at(2)

q(1, "Electric Charges and Fields",
  p(r"An infinitely long uniform line charge distribution of charge per unit length \(\lambda\) lies parallel to the y-axis in the y-z plane at \(z=\frac{\sqrt3}{2}a\) (see figure). If the magnitude of the flux of the electric field through the rectangular surface ABCD lying in the x-y plane with its centre at the origin is \(\frac{\lambda L}{n\varepsilon_0}\) (\(\varepsilon_0\) = permittivity of free space), then the value of n is",
    img(1, 2, (380, 695, 830, 1085), "a line charge parallel to the y-axis at height root 3 over 2 times a above the x-y plane; a rectangle ABCD of length L along y and width a along x lies in the x-y plane centred at the origin")),
  [], {"value": 6, "tolerance": 0},
  p(r"Flux from total cylindrical surface (angle = \(2\pi\)) \(= \frac{Q_{in}}{\varepsilon_0}\)",
    r"Flux from cylindrical surface AB = flux from the given surface",
    img(1, 5, (735, 100, 1030, 390), "cross-section with the line charge at O and the chord AB of width a subtending 30 degrees on each side of the vertical through O", src="sol"),
    r"\(= \frac{Q_{in}}{6\varepsilon_0} = \frac{\lambda\ell}{6\varepsilon_0}\), so \(n = 6\)"))

q(2, "Atoms",
  p(r"Consider a hydrogen atom with its electron in the \(n^{th}\) orbital. An electromagnetic radiation of wavelength 90 nm is used to ionize the atom. If the kinetic energy of the ejected electron is 10.4 eV, then the value of n is (\(hc = 1242\) eV nm)"),
  [], {"value": 2, "tolerance": 0},
  p(r"\(\frac{hc}{\lambda} - \left\{13.6\ \text{eV}\cdot\frac{1}{n^2}\right\} = 10.4\)",
    r"\(\Rightarrow \frac{1242\ \text{eV}}{90} - \frac{13.6}{n^2} = 10.4\)",
    r"\(\Rightarrow \frac{41.4}{3} - \frac{13.6}{n^2} = 10.4 \Rightarrow 13.8 - 10.4 = \frac{13.6}{n^2} \Rightarrow 3.4 = \frac{13.6}{n^2}\)",
    r"\(\Rightarrow n^2 = 4 \Rightarrow n = 2\)"))

q(3, "Gravitation",
  p(r"A bullet is fired vertically upwards with velocity \(v\) from the surface of a spherical planet. When it reaches its maximum height, its acceleration due to the planet's gravity is \(1/4^{th}\) of its value at the surface of the planet. If the escape velocity from the planet is \(v_{esc} = v\sqrt{N}\), then the value of \(N\) is (ignore energy loss due to atmosphere)"),
  [], {"value": 2, "tolerance": 0},
  p(r"When it reaches its maximum height, its acceleration due to the planet's gravity is \(1/4^{th}\) of its value at the surface of the planet.",
    r"\(\frac{GM}{r^2} = \frac{1}{4}\frac{GM}{R^2}\), so \(r = 2R\)",
    "By conservation of mechanical energy",
    r"\(-\frac{GMm}{R} + \frac{1}{2}mv^2 = -\frac{GMm}{r} + 0\)",
    r"\(\Rightarrow \frac{1}{2}mv^2 = \frac{GMm}{2R}\)",
    r"\(v_{esc} = \sqrt{\frac{2GM}{R}} = v\sqrt{N}\), so \(N = 2\)"))

at(3)

q(4, "System of Particles and Rotational Motion",
  p(r"Two identical uniform discs roll without slipping on two different surfaces AB and CD (see figure) starting at A and C with linear speeds \(v_1\) and \(v_2\), respectively, and always remain in contact with the surfaces. If they reach B and D with the same linear speed and \(v_1 = 3\) m/s, then \(v_2\) in m/s is (\(g = 10\) m/s<sup>2</sup>)",
    img(4, 3, (240, 350, 920, 830), "two discs: the first starts at A with speed v1 = 3 m/s on a horizontal surface that slopes down 30 m to B; the second starts at C with speed v2 on a similar surface that slopes down 27 m to D")),
  [], {"value": 7, "tolerance": 0},
  p("Final kinetic energy of both discs is same",
    r"\(\left[\frac{3}{2}\right]\frac{1}{2}m(3)^2 + mg(30) = \frac{3}{2}\frac{1}{2}mv_2^2 + mg(27)\)",
    r"\(\frac{3}{4}\cdot 9 + 300 = \frac{3}{4}v_2^2 + 270\)",
    r"\(\frac{27}{4} + 30 = \frac{3}{4}v_2^2\)",
    r"\(\Rightarrow v_2^2 = 9 + 40 \Rightarrow v_2 = 7\)"))

q(5, "Thermal Properties of Matter",
  p(r"Two spherical stars A and B emit blackbody radiation. The radius of A is 400 times that of B and A emits \(10^4\) times the power emitted from B. The ratio \(\left(\frac{\lambda_A}{\lambda_B}\right)\) of their wavelengths \(\lambda_A\) and \(\lambda_B\) at which the peaks occur in their respective radiation curves is"),
  [], {"value": 2, "tolerance": 0},
  p("According to Wien's displacement law",
    r"\(\lambda_{m_A}T_A = \lambda_{m_B}T_B\)",
    "Ratio of energy radiated per unit time",
    r"\(\frac{E_A}{E_B} = \frac{\sigma T_A^4 A_A}{\sigma T_B^4 A_B}\)",
    r"\(\frac{10^4 E}{E} = \frac{(\sigma)(4\pi)(400r)^2T_A^4}{(\sigma)(4\pi)(r)^2T_B^4}\)",
    r"\(\left\{\frac{\lambda_B}{\lambda_A}\right\}^4 (400)^2 = 10^4\)",
    r"\(\Rightarrow \left\{\frac{\lambda_A}{\lambda_B}\right\}^4 = 2^4 \Rightarrow \frac{\lambda_A}{\lambda_B} = 2\)"))

q(6, "Nuclei",
  p(r"A nuclear power plant supplying electrical power to a village uses a radioactive material of half life \(T\) years as the fuel. The amount of fuel at the beginning is such that the total power requirement of the village is 12.5% of the electrical power available from the plant at that time. If the plant is able to meet the total power needs of the village for a maximum period of \(nT\) years, then the value of \(n\) is"),
  [], {"value": 3, "tolerance": 0},
  p(r"\(E' \times \frac{12.5}{100} = E\)",
    r"\(E = \frac{E'}{8}\) (E = power requirement of the village, E' = power of the plant)",
    r"\(E = \frac{E'}{2^3}\)",
    r"Number of half lives = 3",
    r"So total time required = \(3\times T\) years"))

at(4)

q(7, "Wave Optics",
  p(r"A Young's double slit interference arrangement with slits \(S_1\) and \(S_2\) is immersed in water (refractive index = 4/3) as shown in the figure. The positions of maxima on the surface of water are given by \(x^2 = p^2m^2\lambda^2 - d^2\), where \(\lambda\) is the wavelength of light in air (refractive index = 1), \(2d\) is the separation between the slits and \(m\) is an integer. The value of \(p\) is",
    img(7, 4, (330, 300, 1000, 645), "slits S1 and S2 a distance d above and d below the water surface level, with the water on the right; a point on the water surface is at distance x from the line of the slits")),
  [], {"value": 3, "tolerance": 0},
  p(r"For constructive interference \(\Delta x = m\lambda\)",
    r"\(\frac{4}{3}\sqrt{d^2+x^2} - \sqrt{d^2+x^2} = m\lambda\)",
    r"\(\frac{1}{3}\sqrt{d^2+x^2} = m\lambda\)",
    r"\(x^2 = 9m^2\lambda^2 - d^2\)",
    r"\(p = 3\)"))

q(8, "Ray Optics and Optical Instruments",
  p(r"Consider a concave mirror and a convex lens (refractive index = 1.5) of focal length 10 cm each, separated by a distance of 50 cm in air (refractive index = 1) as shown in the figure. An object is placed at a distance of 15 cm from the mirror. Its erect image formed by this combination has magnification \(M_1\). When the set-up is kept in a medium of refractive index 7/6, the magnification becomes \(M_2\). The magnitude \(\left|\frac{M_2}{M_1}\right|\) is",
    img(8, 4, (240, 838, 760, 1045), "a concave mirror on the left with an object 15 cm in front of it and a convex lens 50 cm from the mirror, on a common axis")),
  [], {"value": 7, "tolerance": 0},
  p("For mirror",
    r"\(M = \frac{f}{f-u} = -\frac{v}{u}\)",
    r"\(M = \frac{-10}{-10+15} = -\frac{v}{-15}\)",
    r"\(M = -2,\ v = -30\) cm",
    "For lens",
    r"\(M' = \frac{f}{f+u} = \frac{10}{10-20} = -1\)",
    r"\(M_1 = 2\)",
    "In liquid",
    r"\(\frac{f'}{f} = \frac{\mu - 1}{\left(\frac{\mu}{\mu_0} - 1\right)} = \frac{7}{4}\) (f' is the focal length of the lens in the medium of refractive index \(\mu_0 = \frac{7}{6}\))",
    r"\(f' = \frac{70}{4}\) cm",
    r"\(M' = \frac{f'}{f'+u} = \frac{\frac{70}{4}}{\frac{70}{4} - 20} = -7\)",
    r"\(M_2 = 14\)",
    r"\(\left|\frac{M_2}{M_1}\right| = 7\)"))

at(5)

q(9, "Experimental Skills",
  p(r"Consider a Vernier callipers in which each 1 cm on the main scale is divided into 8 equal divisions and a screw gauge with 100 divisions on its circular scale. In the Vernier callipers, 5 divisions of the Vernier scale coincide with 4 divisions on the main scale and in the screw gauge, one complete rotation of the circular scale moves it by two divisions on the linear scale. Then:"),
  opts("If the pitch of the screw gauge is twice the least count of the Vernier callipers, the least count of the screw gauge is 0.01 mm.",
       "If the pitch of the screw gauge is twice the least count of the Vernier callipers, the least count of the screw gauge is 0.005 mm.",
       "If the least count of the linear scale of the screw gauge is twice the least count of the Vernier callipers, the least count of the screw gauge is 0.01 mm.",
       "If the least count of the linear scale of the screw gauge is twice the least count of the Vernier callipers, the least count of the screw gauge is 0.005 mm."),
  ["B", "C"],
  p("For Vernier callipers",
    r"\(1\ \text{MSD} = \frac{1}{8}\) cm",
    r"\(5\ \text{VSD} = 4\ \text{MSD}\)",
    r"\(1\ \text{VSD} = \frac{4}{5}\text{MSD} = \frac{4}{5}\times\frac{1}{8} = \frac{1}{10}\) cm",
    r"LC of vernier calliper \(= \frac{1}{8}\) cm \(- \frac{1}{10}\) cm \(= 0.025\) cm",
    "(A) &amp; (B)",
    r"pitch of screw gauge \(= 2\times(0.025) = 0.05\) cm",
    r"Least count of screw gauge \(= \frac{0.05}{100}\) cm \(= 0.005\) mm",
    "(C) &amp; (D)",
    r"Least count of linear scale of screw gauge = 0.05 cm",
    r"pitch \(= 0.05\times 2\) cm \(= 0.1\) cm",
    r"Least count of screw gauge \(= \frac{0.1}{100}\) cm \(= 0.01\) mm"),
  multi=True)

q(10, "Units and Measurement",
  p(r"Planck's constant \(h\), speed of light \(c\) and gravitational constant \(G\) are used to form a unit of length \(L\) and a unit of mass \(M\). Then the correct option(s) is(are)"),
  opts(r"\(M \propto \sqrt{c}\)", r"\(M \propto \sqrt{G}\)", r"\(L \propto \sqrt{h}\)", r"\(L \propto \sqrt{G}\)"),
  ["A", "C", "D"],
  p(r"\(M = h^x c^y G^z\)",
    r"\(M = (ML^2T^{-1})^x(LT^{-1})^y(M^{-1}L^3T^{-2})^z\)",
    r"\(x - z = 1\)",
    r"\(2x + y + 3z = 0\)",
    r"\(-x - y - 2z = 0\)",
    r"\(x = \frac{1}{2},\ y = \frac{1}{2},\ z = \frac{-1}{2}\)",
    r"\(M \propto \sqrt{h}\sqrt{c}\frac{1}{\sqrt{G}}\)",
    "For L",
    r"\(x - z = 0\)",
    r"\(2x + y + 3z = 1\)",
    r"\(-x - y - 2z = 0\)",
    r"\(x = \frac{1}{2},\ y = \frac{-3}{2},\ z = \frac{1}{2}\)",
    r"\(L \propto \sqrt{h}\,\frac{1}{c^{3/2}}\sqrt{G}\)"),
  multi=True)

at(6)

q(11, "Oscillations",
  p(r"Two independent harmonic oscillators of equal mass are oscillating about the origin with angular frequencies \(\omega_1\) and \(\omega_2\) and have total energies \(E_1\) and \(E_2\), respectively. The variations of their momenta \(p\) with positions \(x\) are shown in the figures. If \(\frac{a}{b} = n^2\) and \(\frac{a}{R} = n\), then the correct equation(s) is(are)",
    img(11, 6, (270, 360, 960, 610), "two phase-space plots of momentum p against position x: an ellipse of semi-axis a along x and b along p for energy E1, and a circle of radius R for energy E2")),
  opts(r"\(E_1\omega_1 = E_2\omega_2\)", r"\(\frac{\omega_2}{\omega_1} = n^2\)", r"\(\omega_1\omega_2 = n^2\)", r"\(\frac{E_1}{\omega_1} = \frac{E_2}{\omega_2}\)"),
  ["B", "D"],
  p("For first oscillator",
    r"\(b = ma\omega_1\)",
    r"\(\frac{a}{b} = \frac{1}{m\omega_1} = n^2\)",
    "For second oscillator",
    r"\(\frac{1}{m\omega_2} = 1\)",
    r"\(\frac{\omega_2}{\omega_1} = n^2\)  Ans. B",
    r"\(E_1 = \frac{1}{2}m\omega_1^2a^2\)",
    r"\(E_2 = \frac{1}{2}m\omega_2^2R^2\)",
    r"\(\frac{E_1}{E_2} = \frac{\omega_1^2}{\omega_2^2}\times n^2 = \frac{\omega_1^2}{\omega_2^2}\times\frac{\omega_2}{\omega_1}\)",
    r"\(\frac{E_1}{E_2} = \frac{\omega_1}{\omega_2} \Rightarrow \frac{E_1}{\omega_1} = \frac{E_2}{\omega_2}\)  Ans. D"),
  multi=True)

at(7)

q(12, "System of Particles and Rotational Motion",
  p(r"A ring of mass \(M\) and radius \(R\) is rotating with angular speed \(\omega\) about a fixed vertical axis passing through its centre O with two point masses each of mass \(\frac{M}{8}\) at rest at O. These masses can move radially outwards along two massless rods fixed on the ring as shown in the figure. At some instant the angular speed of the system is \(\frac{8}{9}\omega\) and one of the masses is at a distance of \(\frac{3}{5}R\) from O. At this instant the distance of the other mass from O is",
    img(12, 7, (500, 410, 740, 685), "a horizontal ring rotating with angular speed omega about a vertical axis through its centre O, with two radial rods carrying point masses that move outwards")),
  opts(r"\(\frac{2}{3}R\)", r"\(\frac{1}{3}R\)", r"\(\frac{3}{5}R\)", r"\(\frac{4}{5}R\)"),
  ["C", "D"],
  p("By conservation of angular momentum",
    r"\(MR^2\omega = \left(MR^2 + \frac{M}{8}\frac{9R^2}{25} + \frac{Md^2}{8}\right)\frac{8\omega}{9}\)",
    r"\(R^2 = \left(\frac{200R^2 + 9R^2 + 25d^2}{8\times25}\right)\frac{8}{9}\)",
    r"\(225R^2 - 209R^2 = 25d^2\)",
    r"\(d^2 = \frac{16R^2}{25}\)",
    r"\(d = \frac{4R}{5}\)"),
  multi=True,
  note="The official answer printed under the question is '(C) OR (D) OR (C) and (D)', so options C and D are both accepted. Resonance's answer: D. Students answering (C) alone or (D) alone would be marked wrong, so decide which to keep.", status="NEEDS_REVIEW")

at(8)

q(13, "Electric Charges and Fields",
  p(r"The figures below depict two situations in which two infinitely long static line charges of constant positive line charge density \(\lambda\) are kept parallel to each other. In their resulting electric field, point charges \(q\) and \(-q\) are kept in equilibrium between them. The point charges are confined to move in the \(x\) direction only. If they are given a small displacement about their equilibrium positions, then the correct statement(s) is(are)",
    img(13, 8, (270, 320, 930, 578), "two situations, each with two parallel line charges of density lambda; the first has a point charge +q midway between them on the x axis, the second has a point charge -q midway between them")),
  opts("Both charges execute simple harmonic motion.",
       "Both charges will continue moving in the direction of their displacement.",
       r"Charge \(+q\) executes simple harmonic motion while charge \(-q\) continues moving in the direction of its displacement.",
       r"Charge \(-q\) executes simple harmonic motion while charge \(+q\) continues moving in the direction of its displacement."),
  ["C"],
  p(r"As +q is displaced towards right, the repulsion of right side wire will dominate and the net force on +q will be towards left, and vice versa",
    r"\(F_{restoring} = q\left(\frac{2k\lambda}{d-x} - \frac{2k\lambda}{d+x}\right)\)",
    r"\(F_{restoring} = \frac{2k\lambda(2x)q}{d^2-x^2} \approx \left(\frac{4k\lambda q}{d^2}\right)x\)",
    "Hence SHM",
    r"For \(-q\), as it is displaced towards right the attraction of right side wire will dominate, which forces the \(-q\) charge to move in the same direction of displacement, similarly for other side",
    "Hence it is not SHM."),
  multi=True)

q(14, "Ray Optics and Optical Instruments",
  p(r"Two identical glass rods \(S_1\) and \(S_2\) (refractive index = 1.5) have one convex end of radius of curvature 10 cm. They are placed with the curved surfaces at a distance \(d\) as shown in the figure, with their axes (shown by the dashed line) aligned. When a point source of light \(P\) is placed inside rod \(S_1\) on its axis at a distance of 50 cm from the curved face, the light rays emanating from it are found to be parallel to the axis inside \(S_2\). The distance \(d\) is",
    img(14, 8, (280, 960, 1020, 1085), "two glass rods S1 and S2 on a common axis facing each other with convex ends a distance d apart; a point source P in S1 is 50 cm from its curved face")),
  opts("60 cm", "70 cm", "80 cm", "90 cm"),
  ["B"],
  p(img(14, 15, (140, 740, 690, 930), "ray diagram: rays from the source in S1 cross at a point 20 cm in front of S2 and travel parallel to the axis inside S2; the distance between S1 and the crossing point is d - 20 cm; both radii are 10 cm", src="sol"),
    "At glass rod \\(S_2\\), for refraction \\(1\\to n\\)",
    r"\(\frac{n}{\infty} - \frac{1}{u_2} = \frac{n-1}{+10}\)",
    r"\(\Rightarrow u_2 = -20\)",
    r"At glass rod \(S_1\), for refraction \(n\to 1\)",
    r"\(V_1 = d - 20\)",
    r"\(\frac{1}{d-20} - \frac{n}{(-50)} = \frac{1-n}{-10}\)",
    r"\(\frac{1}{d-20} + \frac{n}{50} = +\frac{1}{20}\)",
    r"\(d = 70\) cm"))

at(9)

q(15, "Moving Charges and Magnetism",
  p(r"A conductor (shown in the figure) carrying constant current \(I\) is kept in the \(x\)-\(y\) plane in a uniform magnetic field \(\vec{B}\). If \(F\) is the magnitude of the total magnetic force acting on the conductor, then the correct statement(s) is(are)",
    img(15, 9, (280, 300, 1020, 415), "a conductor carrying current I along the x direction: a straight length L, a path with two arcs of radius R each, joined at a point with angles pi/6 and pi/4 to the axis, then another straight length L; x and y axes are shown on the right")),
  opts(r"If \(\vec{B}\) is along \(\hat{z}\), \(F \propto (L+R)\)", r"If \(\vec{B}\) is along \(\hat{x}\), \(F = 0\)", r"If \(\vec{B}\) is along \(\hat{y}\), \(F \propto (L+R)\)", r"If \(\vec{B}\) is along \(\hat{z}\), \(F = 0\)"),
  ["A", "B", "C"],
  p(r"\(\vec{F} = i(\vec{\ell}\times\vec{B})\)",
    r"\(= i\{2(L+R)\hat{i}\times\vec{B}\}\)",
    r"If \(\vec{B}\) is along \(\hat{z}\): \(\vec{F} = [i\,2(L+R)B](-\hat{j})\)",
    r"If \(\vec{B}\) is along \(\hat{x}\): \(\vec{F} = 0\)",
    r"If \(\vec{B}\) is along \(\hat{y}\): \(\vec{F} = i\{2(L+R)B\}\hat{k}\)",
    "Alternate solution",
    r"\(d\vec{F} = i(d\vec{\ell}\times\vec{B})\)",
    "In uniform magnetic field",
    r"\(\int d\vec{F} = \int i(d\vec{\ell}\times\vec{B}) = i\left(\int d\vec{\ell}\times\vec{B}\right)\)",
    r"\(\Rightarrow \vec{F} = i(\overrightarrow{PQ}\times\vec{B})\)",
    r"(A) \(F = [i\,2(L+R)B] = 2iB(L+R)\)",
    r"(B) \(F = 0\)",
    r"(C) \(F = [i\,2(L+R)B] = 2iB(L+R)\)",
    r"(D) \(F = [i\,2(L+R)B] = 2iB(L+R)\)"),
  multi=True)

q(16, "Kinetic Theory",
  p(r"A container of fixed volume has a mixture of one mole of hydrogen and one mole of helium in equilibrium at temperature \(T\). Assuming the gases are ideal, the correct statement(s) is(are)"),
  opts(r"The average energy per mole of the gas mixture is \(2RT\).",
       r"The ratio of speed of sound in the gas mixture to that in helium gas is \(\sqrt{6/5}\).",
       "The ratio of the rms speed of helium atoms to that of hydrogen molecules is 1/2.",
       r"The ratio of the rms speed of helium atoms to that of hydrogen molecules is \(1/\sqrt{2}\)."),
  ["A", "B", "D"],
  p(r"Total energy \(= \frac{3}{2}RT + \frac{5}{2}RT = 4RT\)",
    "Average energy per mole of mixture",
    r"\(= \frac{4RT}{2} = 2RT\)",
    r"\(v_{sound} = \sqrt{\frac{\gamma RT}{M}}\)",
    r"\(\gamma_{mix} = \frac{1\times\frac{5}{2} + 1\times\frac{7}{2}}{1\times\frac{3}{2} + 1\times\frac{5}{2}} = \frac{3}{2},\quad M_{mix} = \frac{1\times2 + 1\times4}{2} = 3\)",
    r"\(\frac{v_{sound,mix}}{v_{sound,He}} = \sqrt{\frac{\gamma_{mix}\times M_{He}}{\gamma_{He}\times M_{mix}}} = \sqrt{\frac{6}{5}}\)",
    r"\(v_{rms} = \sqrt{\frac{3RT}{M}}\)",
    r"\(\frac{v_{rms,He}}{v_{rms,H_2}} = \sqrt{\frac{2}{4}} = \sqrt{\frac{1}{2}}\)"),
  multi=True)

at(10)

q(17, "Current Electricity",
  p(r"In an aluminum (Al) bar of square cross section, a square hole is drilled and is filled with iron (Fe) as shown in the figure. The electrical resistivities of Al and Fe are \(2.7\times10^{-8}\ \Omega\) m and \(1.0\times10^{-7}\ \Omega\) m, respectively. The electrical resistance between the two faces P and Q of the composite bar is",
    img(17, 10, (410, 310, 780, 730), "an aluminium bar of 7 mm square cross-section and length 50 mm with a 2 mm square iron core along its length; the faces are P (front) and Q (back)")),
  opts(r"\(\frac{2475}{64}\ \mu\Omega\)", r"\(\frac{1875}{64}\ \mu\Omega\)", r"\(\frac{1875}{49}\ \mu\Omega\)", r"\(\frac{2475}{132}\ \mu\Omega\)"),
  ["B"],
  p(r"\(R_{Al}\) and \(R_{Fe}\) are parallel to each other",
    r"\(\frac{1}{R_{eff}} = \frac{1}{R_{Al}} + \frac{1}{R_{Fe}}\)",
    r"\(\frac{1}{R_{Al}} = \frac{2.7\times10^{-8}\times(.05)}{(.007)^2 - (.002)^2}\) ; \(R_{Fe} = \frac{1.0\times10^{-7}\times(.05)}{(.002)^2}\)",
    r"\(R_{Al} = \frac{2.7\times10^{-8}\times5\times10^{-4}}{10^{-6}\times45\times100} = 3\times10^{-5}\)",
    r"\(R_{Fe} = \frac{10^{-7}}{4\times10^{-6}}5\times10^{-2} = \frac{5}{4}\times10^{-3}\)",
    r"\(\frac{1}{R_{eff}} = \frac{1}{3\times10^{-5}} + \frac{4}{5\times10^{-3}} = \frac{10^5}{3} + \frac{4\times10^3}{5}\)",
    r"\(\frac{1}{R_{eff}} = \frac{15}{5\times10^5 + 12\times10^3} = \frac{15}{5.12\times10^5}\)",
    r"\(\frac{1}{R_{eff}} = \frac{150}{5.12}\ \mu\Omega = \frac{1875}{64}\ \mu\Omega\)"))

q(18, "Dual Nature of Radiation and Matter",
  p(r"For photo-electric effect with incident photon wavelength \(\lambda\), the stopping potential is \(V_0\). Identify the correct variation(s) of \(V_0\) with \(\lambda\) and \(1/\lambda\)."),
  opts(img(18, 10, (230, 910, 430, 1080), "graph of V0 against lambda: a curve falling from a positive value, decreasing and flattening towards the lambda axis"),
       img(18, 10, (680, 910, 890, 1080), "graph of V0 against lambda: a straight line falling from a positive value on the V0 axis to the lambda axis"),
       img(18, 10, (230, 1105, 470, 1280), "graph of V0 against 1/lambda: a straight line rising from a positive intercept on the 1/lambda axis"),
       img(18, 10, (680, 1105, 930, 1280), "graph of V0 against 1/lambda: a curve rising from near the axis and steepening upwards")),
  ["A", "C"],
  p(r"\(\frac{hc}{\lambda} = eV_0 + \phi\)",
    r"\(\Rightarrow V_0 = \frac{hc}{e}\left(\frac{1}{\lambda}\right) - \phi\)"),
  multi=True)

paper.save()
