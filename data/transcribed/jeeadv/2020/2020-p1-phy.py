"""JEE Advanced 2020 Paper 1, Physics (Q1 - Q18 as printed), from Resonance's questions-and-solutions PDF; answers are Resonance's (not the official final key)."""
from transcribe.kit import Paper, opts, p

paper = Paper("2020-p1-phy")
q, img, at = paper.q, paper.img, paper.at

at(3)

q(1, "System of Particles and Rotational Motion",
  p(r"A football of radius R is kept on a hole of radius r (\(r \lt R\)) made on a plank kept horizontally. One end of the plank is now lifted so that it gets tilted making an angle \(\theta\) from the horizontal as shown in the figure below. The maximum value of \(\theta\) so that the football does not start rolling down the plank satisfies (figure is schematic and not drawn to scale)",
    img(1, 3, (388, 535, 802, 752), "a football of radius R resting on a hole of width 2r in a plank tilted at angle theta to the horizontal dashed line")),
  opts(r"\(\sin\theta = \frac{r}{R}\)", r"\(\tan\theta = \frac{r}{R}\)", r"\(\sin\theta = \frac{r}{2R}\)", r"\(\cos\theta = \frac{r}{2R}\)"),
  ["A"],
  p(img(1, 3, (270, 870, 620, 1100), "the ball touching the edge of the hole at the plank: weight mg acts at the centre, the normal reaction acts at the edge, r is the half-width of the hole and theta the angle of tilt"),
    r"\(\sin\theta = \frac{r}{R}\)",
    r"\(mg\sin\theta\sqrt{R^2 - r^2} = mg\cos\theta\, r\)",
    r"\(\tan\theta = \frac{r}{\sqrt{R^2 - r^2}}\)",
    r"\(\sin\theta = \frac{r}{R}\)"))

at(4)

q(2, "Electromagnetic Induction",
  p(r"A light disc made of aluminum (a nonmagnetic material) is kept horizontally and is free to rotate about its axis as shown in the figure. A strong magnet is held vertically at point above the disc away from its axis. On revolving the magnet about the axis of the disc, the disc will (figure is schematic and not drawn to scale)",
    img(2, 4, (400, 250, 795, 495), "an aluminium disc free to rotate about a vertical dashed axis, with a bar magnet (S above N) held vertically above the disc away from the axis")),
  opts("rotate in the direction opposite to the direction of magnet's motion", "rotate in the same direction as the direction of magnet's motion",
       "not rotate and its temperature will remain unchanged", "not rotate but its temperature will slowly rise"),
  ["B"],
  p("Theory Based"),
  note="Option (A) is cut off in the source (\"rotate in the direction opposite to the\"); completed as \"direction of magnet's motion\" to match option (B).")

q(3, "System of Particles and Rotational Motion",
  p(r"A small roller of diameter 20 cm has an axle of diameter 10 cm (see figure below on the left). It is on a horizontal floor and a meter scale is positioned horizontally on its axle with one edge of the scale on top of the axle (see figure on the right). The scale is now pushed slowly on the axle so that it moves without slipping on the axle, and the roller starts rolling without slipping. After the roller has moved 50 cm, the position of the scale will look like (figures are schematic and not drawn to scale)",
    img(3, 4, (360, 868, 500, 995), "a roller with a thinner axle projecting from it"),
    img(3, 4, (558, 872, 812, 997), "side view of the roller: the outer circle of diameter 20 cm, the axle circle of diameter 10 cm, and the meter scale lying horizontally on top of the axle with its left end at the left")),
  opts(img(3, 4, (205, 1015, 400, 1180), "the scale has moved so that its left end is at x = 50 cm from the original position and the axle centre is at x = 50 cm"),
       img(3, 4, (635, 1015, 900, 1180), "the scale's left end has moved to x = 0 marked on the left while the axle centre is at x = 75 cm"),
       img(3, 4, (215, 1200, 410, 1345), "the scale's end at x = 0 and the axle centre at x = 25 cm"),
       img(3, 4, (640, 1200, 920, 1345), "the scale's end at x = 0 and the axle centre at x = 100 cm")),
  ["B"],
  p(r"Angular displacement \(\theta = \frac{S_0}{10} = 5\)",
    img(3, 5, (180, 185, 410, 355), "the roller turned through 5 radians, point B on the axle moving from x = 0 to x = 100 with the axle radius 5 and the roller radius 10"),
    r"Displacement of point B, \(S = r\theta = 15 \times 5 = 75\) cm",
    r"Displacement of roller = 50 cm",
    r"Relative displacement = \(75 - 50 = 25\) cm"))

at(5)

q(4, "Moving Charges and Magnetism",
  p(r"A circular coil of radius \(R\) and \(N\) turns has negligible resistance. As shown in the schematic figure, its two ends are connected to two wires and it is hanging by those wires with its plane being vertical. The wires are connected to a capacitor with charge \(Q\) through a switch. The coil is in a horizontal uniform magnetic field \(B_0\) parallel to the plane of the coil. When the switch is closed, the capacitor gets discharged through the coil in a very short time. By the time the capacitor is discharged fully, magnitude of the angular momentum gained by the coil will be (assume that the discharge time is so short that the coil has hardly rotated during this time)",
    img(4, 5, (495, 605, 700, 810), "a capacitor and switch connected by two wires to a vertical circular coil hanging in a horizontal magnetic field B0 directed to the right in the plane of the coil")),
  opts(r"\(\frac{\pi}{2}NQB_0R^2\)", r"\(\pi NQB_0R^2\)", r"\(2\pi NQB_0R^2\)", r"\(4\pi NQB_0R^2\)"),
  ["B"],
  p(r"\(\tau = MB\sin 90^\circ\)",
    r"\(\tau = N I \pi R^2 B\)",
    r"\(\Delta L = \int_0^t \tau\,dt = N\pi R^2 B\int_0^t I\,dt\)",
    r"\(\Delta L = N\pi R^2 B\,Q\)"))

q(5, "Wave Optics",
  p(r"A parallel beam of light strikes a piece of transparent glass having cross section as shown in the figure below. Correct shape of the emergent wave front will be (figures are schematic and not drawn to scale)",
    img(5, 5, (478, 1090, 715, 1240), "parallel light rays from the left strike a glass piece whose right face is flat on the top and bottom and has a curved bulging profile between, with air on both sides")),
  opts(img(5, 5, (200, 1250, 242, 1390), "a wavy wavefront, concave on the left at the top and convex at the bottom"),
       img(5, 5, (415, 1250, 457, 1390), "a wavy wavefront, the mirror image of option A"),
       img(5, 5, (630, 1250, 672, 1390), "a nearly straight wavefront with a single bulge to the right in the middle"),
       img(5, 5, (848, 1245, 888, 1390), "a nearly straight wavefront with a single bulge to the left in the middle")),
  ["A"],
  p(r"Optical path length of ray (ii) is greater therefore correct (A).",
    img(5, 6, (170, 195, 360, 455), "the glass piece with three rays 1, 2 and 3 passing through at different thicknesses; ray 2 passes through the greatest thickness")))

at(6)

q(6, "Mechanical Properties of Fluids",
  p(r"An open-ended U-tube of uniform cross-sectional area contains water (density \(10^3\) kg m<sup>&minus;3</sup>). Initially the water level stands at 0.29 m from the bottom in each arm. Kerosene oil (a water-immiscible liquid) of density 800 kg m<sup>&minus;3</sup> is added to the left arm until its length is 0.1 m, as shown in the schematic figure below. The ratio \(\left(\frac{h_1}{h_2}\right)\) of the heights of the liquid in the two arms is",
    img(6, 6, (458, 637, 712, 812), "an open U-tube: the left arm holds a 0.1 m column of kerosene on top of water and its total liquid height is h1; the right arm holds water only with liquid height h2")),
  opts(r"\(\frac{15}{14}\)", r"\(\frac{35}{33}\)", r"\(\frac{7}{6}\)", r"\(\frac{5}{4}\)"),
  ["B"],
  p(img(6, 6, (180, 985, 590, 1130), "the U-tube with kerosene of height 0.1 m on the left, water 0.29 - x below it on the left, water 0.29 + x on the right, and points 1 and 2 at the bottom"),
    r"\(p_1 = p_2\)",
    r"\(p_0 + 800\,g \times 0.1 + 1000\,g(0.29 - x) = 1000\,g(0.29 + x) + p_0\)",
    r"\(0.8 + 2.9 - 10x = 2.9 + 10x\)",
    r"\(x = \frac{0.8}{20} = 0.04\)",
    r"\(h_1 = 0.1 + 0.29 - x = 0.35\)",
    r"\(h_2 = 0.29 + x = 0.33\)",
    r"\(\frac{h_1}{h_2} = \frac{35}{33} = 1.06\)"))

at(7)

q(7, "Atoms",
  p(r"A particle of mass \(m\) moves in circular orbits with potential energy \(V(r) = Fr\), where \(F\) is a positive constant and \(r\) is its distance from the origin. Its energies are calculated using the Bohr model. If the radius of the particle's orbit is denoted by \(R\) and its speed and energy are denoted by \(v\) and \(E\), respectively, then for the \(n^{\text{th}}\) orbit (here \(h\) is the Planck's constant)"),
  opts(r"\(R \propto n^{1/3}\) and \(v \propto n^{2/3}\)", r"\(R \propto n^{2/3}\) and \(v \propto n^{1/3}\)",
       r"\(E = \frac{3}{2}\left(\frac{n^2h^2F^2}{4\pi^2 m}\right)^{1/3}\)", r"\(E = 2\left(\frac{n^2h^2F^2}{4\pi^2 m}\right)^{1/3}\)"),
  ["B", "C"],
  p(r"\(U = F\,r\)",
    r"\(F_c = -\frac{dU}{dr} = -F\)",
    r"\(\frac{mv^2}{r} = F\)",
    r"\(mvr = \frac{nh}{2\pi}\)",
    r"\(\frac{(mvr)^2}{mv^2r} = \frac{n^2h^2}{4\pi^2 F}\)",
    r"\(mr^3 = \frac{n^2h^2}{4\pi^2 F}\)",
    r"\(r = \left(\frac{n^2h^2}{4\pi^2 mF}\right)^{1/3}\)",
    r"\(r \propto n^{2/3}\)",
    r"\(E = U + K = Fr + \frac{1}{2}mv^2 = Fr + \frac{1}{2}Fr\)",
    r"\(E = \frac{3}{2}Fr\)",
    r"Putting the value of \(r\): \(E = \frac{3}{2}F\left(\frac{n^2h^2}{4\pi^2 mF}\right)^{1/3}\)"),
  multi=True)

at(8)

q(8, "Thermal Properties of Matter",
  p(r"The filament of a light bulb has surface area 64 mm<sup>2</sup>. The filament can be considered as a black body at temperature 2500 K emitting radiation like a point source when viewed from far. At night the light bulb is observed from a distance of 100 m. Assume the pupil of the eyes of the observer to be circular with radius 3 mm. Then (Take Stefan-Boltzmann constant = \(5.67 \times 10^{-8}\) Wm<sup>&minus;2</sup>K<sup>&minus;4</sup>, Wien's displacement constant = \(2.90 \times 10^{-3}\) m-K, Planck's constant = \(6.63 \times 10^{-34}\) Js, speed of light in vacuum = \(3.00 \times 10^{8}\) ms<sup>&minus;1</sup>)"),
  opts(r"power radiated by the filament is in the range 642 W to 645 W",
       r"radiated power entering into one eye of the observer is in the range \(3.15 \times 10^{-8}\) W to \(3.25 \times 10^{-8}\) W",
       r"the wavelength corresponding to the maximum intensity of light is 1160 nm",
       r"taking the average wavelength of emitted radiation to be 1740 nm, the total number of photons entering per second into one eye of the observer is in the range \(2.75 \times 10^{11}\) to \(2.85 \times 10^{11}\)"),
  ["B", "C", "D"],
  p(r"\(\sigma A e T^4 = P\)",
    r"\(5.67 \times 10^{-8} \times 64 \times 10^{-6} \times 1 \times (2500)^4\)",
    r"\(14175 \times 10^{-14} \times 10^{8} \times 10^{4}\)",
    r"(a) \(141.75\) W",
    r"(b) \(\frac{\sigma A e T^4}{4\pi(100)^2} \times \pi(3\times10^{-3})^2 = 141.75 \times \frac{9\times10^{-6}}{4\times10^{4}}\)",
    r"\(318.937 \times 10^{-10}\)",
    r"\(3.18937 \times 10^{-8}\) W",
    r"(c) \(\lambda T = b\)",
    r"\(\lambda = \frac{2.90\times10^{-3}}{2500} = 1160\) nm",
    r"(d) \(3.18937 \times 10^{-8} = \left(\frac{n}{\text{sec}}\right)\frac{hc}{\lambda}\)",
    r"\(n = 3.18937\times10^{-8}\times\frac{\lambda}{hc} = 3.18937\times10^{-8}\times\frac{1740\times10^{-9}}{6.63\times10^{-34}\times3\times10^{8}}\)",
    r"\(n = 279 \times 10^{-17} \times 10^{34} \times 10^{-8}\)",
    r"\(279 \times 10^{9} = 2.79 \times 10^{11}\)"),
  multi=True)

q(9, "Units and Measurement",
  p(r"Sometimes it is convenient to construct a system of units so that all quantities can be expressed in terms of only one physical quantity. In one such system, dimensions of different quantities are given in terms of a quantity \(X\) as follows: [position] = \([X^{\alpha}]\); [speed] = \([X^{\beta}]\); [acceleration] = \([X^{p}]\); [linear momentum] = \([X^{q}]\); [force] = \([X^{r}]\). Then"),
  opts(r"\(\alpha + p = 2\beta\)", r"\(p + q - r = \beta\)", r"\(p - q + r = \alpha\)", r"\(p + q + r = \beta\)"),
  ["A", "B"],
  p(r"\(\frac{p}{f} = x^{\gamma - \delta}\)",
    r"\(\frac{mv}{ma} = x^{\gamma - \delta}\); \(\frac{v}{a} = x^{\gamma - \delta}\)",
    r"but given that \(\frac{v}{a} = x^{\alpha - \beta}\)",
    r"So \(\gamma - \delta = \alpha - \beta\)",
    r"So \(\alpha - \beta - \gamma + \delta = 0\)"),
  multi=True,
  note="The printed working breaks off after the first step and uses symbols (gamma, delta) not defined in the question.")

at(9)

q(10, "Electric Charges and Fields",
  p(r"A uniform electric field, \(\vec{E} = -4000\sqrt{3}\,\hat{y}\) NC<sup>&minus;1</sup> is applied in a region. A charged particle of mass m carrying positive charge q is projected in this region with an initial speed of \(2\sqrt{10}\times10^{6}\) ms<sup>&minus;1</sup>. This is aimed to hit a target T, which is 5 m away from its entry point into the field as shown schematically in the figure. Take \(\frac{q}{m} = 10^{10}\) Ckg<sup>&minus;1</sup>, Then",
    img(10, 9, (385, 285, 740, 585), "a region of uniform field E pointing downward; a particle enters at the left at angle theta above the horizontal with speed u and the target T lies on the horizontal dashed line 5 m away")),
  opts(r"the particle will hit T if projected at an angle 45&deg; from the horizontal",
       r"the particle will hit T if projected either at an angle 30&deg; or 60&deg; from the horizontal",
       r"time taken by the particle to hit T could be \(\sqrt{\frac{5}{6}}\ \mu\)s as well as \(\sqrt{\frac{5}{2}}\ \mu\)s",
       r"time taken by the particle to hit T is \(\sqrt{\frac{5}{3}}\ \mu\)s"),
  ["B", "C"],
  p(r"\(a_y = \frac{qE}{m} = 4\sqrt{3}\times10^{12}\) m/s<sup>2</sup>",
    img(10, 9, (200, 900, 600, 1020), "a projectile path from the ground at angle theta with initial speed u, with the field E pointing downward"),
    r"\(R = \frac{u^2\sin 2\theta}{a_y}\)",
    r"\(\sin 2\theta = \frac{R\,a_y}{u^2} = \frac{\sqrt{3}}{2}\)",
    r"\(\theta = 30^\circ\) or \(60^\circ\)",
    r"\(T = \frac{2u\sin 30^\circ}{a_y}\) or \(\frac{2u\sin 60^\circ}{a_y}\)",
    r"\(= \sqrt{\frac{5}{6}}\ \mu\)s or \(\sqrt{\frac{5}{2}}\ \mu\)s"),
  multi=True,
  note="Option (C) prints the second time with unit \"µm\"; read as µs.")

at(10)

q(11, "Current Electricity",
  p(r"Shown in the figure is a semi-circular metallic strip that has thickness t and resistivity \(\rho\). Its inner radius is \(R_1\) and outer radius is \(R_2\). If a voltage \(V_0\) is applied between its two ends, a current \(I\) flows in it. In addition, it is observed that a transverse voltage \(\Delta V\) develops between its inner and outer surfaces due to purely kinetic effects of moving electrons (ignore any role of the magnetic field due to the current). Then (figure is schematic and not drawn to scale)",
    img(11, 10, (395, 268, 797, 592), "a semicircular metallic strip with inner radius R1 and outer radius R2, the transverse voltage delta V marked across the strip, and a battery V0 connected to its two ends with current I")),
  opts(r"\(I = \frac{V_0 t}{\pi\rho}\ln\left(\frac{R_2}{R_1}\right)\)", r"the outer surface is at a higher voltage than the inner surface",
       r"the outer surface is at a lower voltage than the inner surface", r"\(\Delta V \propto I^2\)"),
  ["A", "C", "D"],
  p(img(11, 10, (185, 835, 495, 1125), "the semicircular strip of radii R1 and R2 connected to the battery V0, with a thin semicircular element of radius r"),
    r"Resistance of the strip \(= \rho\,\frac{\pi r}{t\,dr}\)",
    r"R = net resistance",
    r"\(\frac{1}{R} = \int \frac{t\,dr}{\pi r\,\rho} = \frac{t}{\pi\rho}\int_{R_1}^{R_2}\frac{dr}{r}\)",
    r"\(R = \frac{\pi\rho}{t\ln\left(\frac{R_2}{R_1}\right)}\)",
    r"hence current \(i = \frac{V_0}{R} = \frac{V_0 t\ln\frac{R_2}{R_1}}{\pi\rho}\)",
    r"for elementary \(dr\): \(di = \frac{V_0}{\rho\left(\frac{\pi r}{t\,dr}\right)} = \frac{V_0 t\,dr}{\rho\pi r}\)",
    r"\(i = nAev\)",
    r"\(\frac{V_0 t\,dr}{\rho\pi r} = n t\,dr\,e v\)",
    r"\(eE = m\frac{v^2}{r} = m\frac{V_0^2}{n^2 e^2\rho^2\pi^2 r^2}\cdot\frac{1}{r}\propto\frac{1}{r^3}\)",
    r"\(E \propto \frac{1}{r^3}\); \(E = k\frac{1}{r^3}\)",
    r"\(\Delta V = \int E\,dr = k\int_{R_1}^{R_2}\frac{dr}{r^3} \propto V_0^2\)",
    r"\(\therefore\ \Delta V \propto i^2\)"),
  multi=True)

at(11)

q(12, "Kinetic Theory",
  p(r"As shown schematically in the figure, two vessels contain water solutions (at temperature \(T\)) of potassium permanganate (\(\mathrm{KMnO_4}\)) of different concentrations \(n_1\) and \(n_2\) (\(n_1 \gt n_2\)) molecules per unit volume with \(\Delta n = (n_1 - n_2) \ll n_1\). When they are connected by a tube of small length \(l\) and cross-sectional area \(S\), \(\mathrm{KMnO_4}\) starts to diffuse from the left to the right vessel through the tube. Consider the collection of molecules to behave as dilute ideal gases and the difference in their partial pressure in the two vessels causing the diffusion. The speed \(v\) of the molecules is limited by the viscous force \(-\beta v\) on each molecule, where \(\beta\) is a constant. Neglecting all terms of the order \((\Delta n)^2\), which of the following is/are correct? (\(k_B\) is the Boltzmann constant)",
    img(12, 11, (470, 995, 722, 1215), "two vessels of KMnO4 solution, the left darker with concentration n1 and the right lighter with n2, joined near the bottom by a tube of length l and cross-section S")),
  opts(r"the force causing the molecules to move across the tube is \(\Delta n\,k_B T S\)", r"force balance implies \(n_1\beta v l = \Delta n\,k_B T\)",
       r"total number of molecules going across the tube per sec is \(\left(\frac{\Delta n}{l}\right)\left(\frac{k_B T}{\beta}\right)S\)",
       r"rate of molecules getting transferred through the tube does not change with time"),
  ["A", "B", "C"],
  p(img(12, 12, (222, 135, 515, 195), "the tube with pressure force P1 A acting on the left end and P2 A on the right end"),
    r"(A) \(F = \Delta P\cdot A = (P_1 - P_2)A\)",
    r"\(= n_1 RTA - n_2 RTA\)",
    r"\(F = \Delta n\,RTA\)",
    r"(B) \(\beta v \times (n_1 \times A \times l) = \Delta n\,k T A\)",
    r"\(\beta v n_1 l = \Delta n\,kT\)",
    r"(C) \(\frac{dN}{dt} = S \times v \times n_1\)",
    r"\(= S n_1 \times \frac{\Delta n\,kT}{\beta n_1 l} = \frac{S\,\Delta n\,kT}{\beta l}\)",
    r"(D) \(\Delta n\) decreasing, then \(\frac{dN}{dt}\) decreasing"),
  multi=True)

q(13, "Laws of Motion",
  p(r"Put a uniform meter scale horizontally on your extended index fingers with the left one at 0.0 cm and the right one at 90.00 cm. when you attempt to move both the fingers slowly towards the center, initially only the left finger slips with respect to the scale and the right finger does not. After some distance, the left finger stops and the right one starts slipping. Then the right finger stops at a distance \(x_R\) from the center (50.00 cm) of the scale and the left one starts slipping again. This happens because of the difference in the frictional forces on the two fingers. If the coefficients of static and dynamic friction between the fingers and the scale are 0.40 and 0.32, respectively, the value of \(x_R\) (in cm) is ...... ."),
  [], {"value": 25.6, "tolerance": 0.01},
  p(img(13, 12, (180, 1035, 460, 1390), "free-body sketches of the scale on the two fingers at two stages, with distances 5x and 4x (50 and 40) from the centre, kinetic and static friction forces f_k and f_s, and normal reactions N1 and N2"),
    img(13, 13, (180, 280, 465, 420), "the final stage: left finger 32 cm from the centre, right finger at x_R = 4x'' from the centre, with f_k on the left and f_s on the right"),
    r"\(5x' = 40\)",
    r"\(x' = \frac{40}{5}\)",
    r"\(\therefore\ 4x' = 32\)",
    r"\(5x'' = 32\)",
    r"\(x'' = \frac{32}{5}\)",
    r"\(\therefore\ 4x'' = \frac{4}{5}\times 32 = x_R\)",
    r"\(x_R = 25.6\)"))

at(13)

q(14, "Mechanical Properties of Fluids",
  p(r"When water is filled carefully in a glass, one can fill it to a height \(h\) above the rim of the glass due to the surface tension of water. To calculate \(h\) just before water starts flowing, model the shape of the water above the rim as a disc of thickness \(h\) having semicircular edges, as shown schematically in the figure. When the pressure of water at the bottom of this disc exceeds what can be withstood due to the surface tension, the water surface breaks near the rim and water starts flowing from there. If the density of water, its surface tension and the acceleration due to gravity are \(10^3\) kg m<sup>&minus;3</sup>, 0.07 Nm<sup>&minus;1</sup> and 10 ms<sup>&minus;2</sup>, respectively, the value of \(h\) (in mm) is __________.",
    img(14, 13, (493, 797, 700, 1045), "a glass filled with water, with a disc-shaped bulge of height h above the rim")),
  [], {"value": 3.74, "tolerance": 0.01},
  p(r"\(P_0 = \rho g h\)",
    r"\(\frac{2T}{r} = P_0\)",
    r"\(\rho g h = \frac{T}{r}\)",
    r"\(\rho g h = \frac{T}{h}\times 2\)",
    r"\(h^2 = \frac{4T}{\rho g} = \frac{2\times0.07}{10^3\times10}\)",
    r"\(h = \sqrt{14} = 3.74\times10^{-3}\) m",
    r"Alternative",
    r"\(T(2r) = \frac{\rho g h}{2}(2r)h\)"),
  status="NEEDS_REVIEW",
  note="The page prints \"Ans. 5.29\" but Resonance's answer key and the printed working both give 3.74 mm (sqrt(14)). 3.74 is used. The working as printed is also loose (the 'alternative' is cut off), so check the value.")

at(14)

q(15, "Oscillations",
  p(r"One end of a spring of negligible unstretched length and spring constant \(k\) is fixed at the origin (0, 0). A point particle of mass \(m\) carrying a positive charge \(q\) is attached at its other end. The entire system is kept on a smooth horizontal surface. When a point dipole \(\vec{p}\) pointing towards the charge \(q\) is fixed at the origin, the spring gets stretched to a length \(l\) and attains a new equilibrium position (see figure below). If the point mass is now displaced slightly by \(\Delta l \ll l\) from its equilibrium position and released, it is found to oscillate at frequency \(\frac{1}{\delta}\sqrt{\frac{k}{m}}\). The value of \(\delta\) is ______.",
    img(15, 14, (385, 360, 810, 615), "x-y axes with a point dipole p at the origin pointing along +x, a spring joining the origin to the charge q on the x axis at distance l")),
  [], {"value": 3.14, "tolerance": 0.01},
  p(r"Original frequency \(f = \frac{1}{2\pi}\sqrt{\frac{k}{m}}\)",
    r"If dipole appears, at equilibrium",
    r"\(\frac{2kp}{(l + x_0)^3}\,q = Kx_0\) &nbsp; ............(i)",
    r"Now disturbed",
    r"\(m\ddot{x} = \frac{2kp}{(l + x_0 + x)^3}\,q - k(x_0 + x)\)",
    r"\(ma = \frac{2kpq}{(l + x_0)^3}\left[1 + \frac{x}{l + x_0}\right]^{-3} - k(x_0 + x)\)",
    r"\(= \frac{2kpq}{(l + x_0)^3}\left[1 - \frac{3x}{l + x_0}\right] - k(x_0 + x) = -\frac{6kpqx}{(l + x_0)^4} - kx\)",
    r"\(= -\frac{3x}{l + x_0}\,kx_0 - kx = -kx\left[\frac{3x_0}{l + x_0} + 1\right]\)",
    r"As \(l\) is negative, \(ma = -kx\cdot 4\); \(a = \frac{4k}{m}\)",
    r"New frequency: \(f' = \frac{1}{2\pi}\sqrt{\frac{4k}{m}} = 2f = \frac{1}{\pi}\sqrt{\frac{k}{m}}\)",
    r"\(\therefore\ \delta = \pi = 3.14\)"),
  note="The printed working is garbled in places (it uses λ for the frequency constant and contains a stray 'l is negative' step); only the answer 3.14 is checked.")

q(16, "Thermodynamics",
  p(r"Consider one mole of helium gas enclosed in a container at initial pressure \(P_1\) and volume \(V_1\). It expands isothermally to volume \(4V_1\). After this, the gas expands adiabatically and its volume becomes \(32V_1\). The work done by the gas during isothermal and adiabatic expansion processes are \(W_{iso}\) and \(W_{adia}\), respectively. If the ratio \(\frac{W_{iso}}{W_{adia}} = f\ln 2\), then \(f\) is ________."),
  [], {"value": 1.77, "tolerance": 0.01},
  p(r"The gas goes from volume \(v\) at temperature \(T\) (isothermally, \(W_1\)) to \(4v\), then (adiabatically, \(Q = 0\), \(W_2\)) to \(32v\) at temperature \(T'\).",
    r"\(\therefore\ \gamma = \frac{5}{3}\)",
    r"In isothermal process: \(W_1 = nRT\ln\frac{4v}{v} = 2nRT\ln 2\)",
    r"In adiabatic process: \(T(4v)^{\gamma - 1} = T'(32v)^{\gamma - 1}\)",
    r"\(T' = T(8)^{1 - \gamma} = T\times 8^{-2/3} = \frac{T}{4}\)",
    r"\(W_2 = -n\frac{3}{2}R(T' - T) = +\frac{3}{2}nR\,\frac{3T}{4} = \frac{9}{8}nRT\)",
    r"\(\frac{W_1}{W_2} = \frac{2nRT\ln 2}{\frac{9}{8}nRT} = \frac{16}{9}\ln 2\)",
    r"Ans. \(= \frac{16}{9} = 1.77\)"))

q(17, "Waves",
  p(r"A stationary tuning fork is in resonance with an air column in a pipe. If the tuning fork is moved with a speed of 2 ms<sup>&minus;1</sup> in front of the open end of the pipe and parallel to it, the length of the pipe should be changed for the resonance to occur with the moving tuning fork. If the speed of sound in air is 320 ms<sup>&minus;1</sup>, the smallest value of the percentage change required in the length of the pipe is ____________."),
  [], {"value": 0.62, "tolerance": 0.01},
  p(r"\(f = \frac{V}{4L_1}\)",
    r"\(f\left(\frac{320 + 0}{320 - 2}\right) = \frac{V}{4L_2}\)",
    r"\(\Rightarrow\ \frac{L_2}{4} = \frac{318}{320}\)",
    r"\(\frac{4 - L_2}{4} = \frac{2}{320}\)",
    r"\(\frac{\Delta L}{L}\times100\% = \frac{20}{32}\% = 0.62\%\)"))

at(16)

q(18, "Electric Charges and Fields",
  p(r"A circular disc of radius \(R\) carries surface charge density \(\sigma(r) = \sigma_0\left(1 - \frac{r}{R}\right)\), where \(\sigma_0\) is a constant and \(r\) is the distance from the center of the disc. Electric flux through a large spherical surface that encloses the charged disc completely is \(\phi_0\). Electric flux through another spherical surface of radius \(\frac{R}{4}\) and concentric with the disc is \(\phi\). Then the ratio \(\frac{\phi_0}{\phi}\) is __________."),
  [], {"value": 6.4, "tolerance": 0.01},
  p(r"Consider a ring element of radius \(r\) and thickness \(dr\) in the disc; charge of element \(dQ = (2\pi r\,dr)\sigma = 2\pi r\,dr\,\sigma_0\left(1 - \frac{r}{R}\right)\)",
    r"charge of disc up to radius \(r = \int\) charge of element ring",
    r"\(Q = \int 2\pi r\sigma_0\left(1 - \frac{r}{R}\right)dr\)",
    r"\(Q = 2\pi\sigma_0\left(\frac{r^2}{2} - \frac{r^3}{3R}\right)\)",
    r"\(\phi_0 = \frac{\text{charge up to } R}{\epsilon_0}\)",
    r"\(\phi = \frac{\text{charge up to } \frac{R}{4}}{\epsilon_0} = 2\pi\sigma_0\left(\frac{R^2}{16\times2} - \frac{R^3}{64\times3R}\right)\cdot\frac{1}{\epsilon_0}\)",
    r"\(\frac{\phi_0}{\phi} = 6.4\)"),
  note="The printed working ends with 6.2, a slip; the integrals give 32/5 = 6.4, which matches the answer key.")

paper.save()
