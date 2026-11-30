"""JEE Advanced 2014 Paper 2, Physics (Q1 - Q20 as printed), from the archived official paper with answers."""
from transcribe.kit import Paper, opts, p
paper = Paper("2014-p2-phy")
q, img, at = paper.q, paper.img, paper.at

at(1)

q(1, "Work, Energy and Power",
  p(r"A tennis ball is dropped on a horizontal smooth surface. It bounces back to its original position after hitting the surface. The force on the ball during the collision is proportional to the length of compression of the ball. Which one of the following sketches describes the variation of its kinetic energy \(K\) with time \(t\) most appropriately? The figures are only illustrative and not to the scale."),
  opts(img(1, 1, (215, 665, 610, 860), "graph of K against t: K rises as a curve, drops sharply to near zero at the collision and rises again, then falls to zero in a curve"),
       img(1, 1, (720, 655, 1125, 830), "graph of K against t: K rises with increasing slope, drops sharply to near zero at the collision and rises again, then decreases with decreasing slope to zero"),
       img(1, 1, (200, 990, 610, 1160), "graph of K against t: K rises with increasing slope to a flat top and then falls with decreasing slope, symmetric about the middle, with no dip"),
       img(1, 1, (720, 925, 1130, 1115), "graph of K against t: K rises linearly, drops sharply to near zero at the collision and rises again, then falls linearly to zero")),
  ["B"], None)

at(2)

q(2, "Laws of Motion",
  p(r"A wire, which passes through the hole in a small bead, is bent in the form of quarter of a circle. The wire is fixed vertically on ground as shown in the figure. The bead is released from near the top of the wire and it slides along the wire without friction. As the bead moves from A to B, the force it applies on the wire is",
    img(2, 2, (320, 280, 500, 450), "a quarter circle of wire fixed vertically on the ground, with the bead at the top end A and the lower end B on the ground, the 90 degree angle at the centre")),
  opts("always radially outwards.",
       "always radially inwards.",
       "radially outwards initially and radially inwards later.",
       "radially inwards initially and radially outwards later."),
  ["D"], None)

q(3, "Experimental Skills",
  p(r"During an experiment with ametre bridge, the galvanometer shows a null point when the jockey is pressed at 40.0 cm using a standard resistance of 90 \(\Omega\), as shown in the figure. The least count of the scale used in the metre bridge is 1 mm. The unknown resistance is",
    img(3, 2, (385, 880, 795, 1110), "a metre bridge with unknown resistance R in the left gap and a 90 ohm standard resistance in the right gap, a battery across the gaps, a galvanometer connected to the jockey, and the null point at 40.0 cm from the left end")),
  opts(r"\(60 \pm 0.15\ \Omega\)", r"\(135 \pm 0.56\ \Omega\)", r"\(60 \pm 0.25\ \Omega\)", r"\(135 \pm 0.23\ \Omega\)"),
  ["C"], None)

at(3)

q(4, "Electric Charges and Fields",
  p(r"Charges \(Q\), \(2Q\) and \(4Q\) are uniformly distributed in three dielectric solid spheres 1, 2 and 3 of radii \(R/2\), \(R\) and \(2R\), respectively, as shown in figure. If magnitudes of the electric fields at point P at a distance \(R\) from the center of spheres 1, 2 and 3 are \(E_1\), \(E_2\) and \(E_3\) respectively, then",
    img(4, 3, (270, 290, 890, 480), "three solid spheres: sphere 1 of radius R/2 with charge Q, sphere 2 of radius R with charge 2Q and sphere 3 of radius 2R with charge 4Q, with the point P at distance R from the centre of each")),
  opts(r"\(E_1 \gt E_2 \gt E_3\)", r"\(E_3 \gt E_1 \gt E_2\)", r"\(E_2 \gt E_1 \gt E_3\)", r"\(E_3 \gt E_2 \gt E_1\)"),
  ["C"], None)

q(5, "Ray Optics and Optical Instruments",
  p(r"A point source \(S\) is placed at the bottom of a transparent block of height 10 mm and refractive index 2.72. It is immersed in a lower refractive index liquid as shown in the figure. It is found that the light emerging from the block to the liquid forms a circular bright spot of diameter 11.54 mm on the top of the block. The refractive index of the liquid is",
    img(5, 3, (475, 965, 780, 1100), "a transparent block immersed in a liquid, with the point source S at the middle of the bottom face of the block and a bright spot on the top face")),
  opts("1.21", "1.30", "1.36", "1.42"),
  ["C"], None)

at(4)

q(6, "Thermal Properties of Matter",
  p(r"Parallel rays of light of intensity \(I = 912\ \text{W m}^{-2}\) are incident on a spherical black body kept in surroundings of temperature 300 K. Take Stefan-Boltzmann constant \(\sigma = 5.7 \times 10^{-8}\ \text{W m}^{-2}\text{K}^{-4}\) and assume that the energy exchange with the surroundings is only through radiation. The final steady state temperature of the black body is close to"),
  opts("330 K", "660 K", "990 K", "1550 K"),
  ["A"], None)

q(7, "Dual Nature of Radiation and Matter",
  p(r"A metal surface is illuminated by light of two different wavelengths 248 nm and 310 nm. The maximum speeds of the photoelectrons corresponding to these wavelengths are \(u_1\) and \(u_2\), respectively. If the ratio \(u_1 : u_2 = 2 : 1\) and \(hc = 1240\ \text{eV nm}\), the work function of the metal is nearly"),
  opts("3.7 eV", "3.2 eV", "2.8 eV", "2.5 eV"),
  ["A"], None)

q(8, "Atoms",
  p(r"If \(\lambda_{Cu}\) is the wavelength of \(K_\alpha\) X-ray line of copper (atomic number 29) and \(\lambda_{Mo}\) is the wavelength of the \(K_\alpha\) X-ray line of molybdenum (atomic number 42), then the ratio \(\lambda_{Cu}/\lambda_{Mo}\) is close to"),
  opts("1.99", "2.14", "0.50", "0.48"),
  ["B"], None)

at(5)

q(9, "Gravitation",
  p(r"A planet of radius \(R = \frac{1}{10} \times\) (radius of Earth) has the same mass density as Earth. Scientists dig a well of depth \(\frac{R}{5}\) on it and lower a wire of the same length and of linear mass density \(10^{-3}\ \text{kg m}^{-1}\) into it. If the wire is not touching anywhere, the force applied at the top of the wire by a person holding it in place is (take the radius of Earth = \(6 \times 10^6\) m and the acceleration due to gravity on Earth is 10 m s<sup>&minus;2</sup>)"),
  opts("96 N", "108 N", "120 N", "150 N"),
  ["B"], None)

q(10, "Mechanical Properties of Fluids",
  p(r"A glass capillary tube is of the shape of a truncated cone with an apex angle \(\alpha\) so that its two ends have cross sections of different radii. When dipped in water vertically, water rises in it to a height \(h\), where the radius of its cross section is \(b\). If the surface tension of water is \(S\), its density is \(\rho\), and its contact angle with glass is \(\theta\), the value of \(h\) will be (\(g\) is the acceleration due to gravity)",
    img(10, 5, (550, 760, 740, 1070), "a conical capillary tube dipped vertically in a beaker of water, with water risen to height h inside the tube")),
  opts(r"\(\frac{2S}{b\rho g}\cos(\theta - \alpha)\)",
       r"\(\frac{2S}{b\rho g}\cos(\theta + \alpha)\)",
       r"\(\frac{2S}{b\rho g}\cos(\theta - \alpha/2)\)",
       r"\(\frac{2S}{b\rho g}\cos(\theta + \alpha/2)\)"),
  ["D"], None)

at(6)

q(11, "Thermodynamics",
  p(r"In the figure a container is shown to have a movable (without friction) piston on top. The container and the piston are all made of perfectly insulating material allowing no heat transfer between outside and inside the container. The container is divided into two compartments by a rigid partition made of a thermally conducting material that allows slow transfer of heat. The lower compartment of the container is filled with 2 moles of an ideal monatomic gas at 700 K and the upper compartment is filled with 2 moles of an ideal diatomic gas at 400 K. The heat capacities per mole of an ideal monatomic gas are \(C_V = \frac{3}{2}R\), \(C_P = \frac{5}{2}R\), and those for an ideal diatomic gas are \(C_V = \frac{5}{2}R\), \(C_P = \frac{7}{2}R\).",
    img(11, 6, (485, 625, 610, 850), "a container with a movable piston on top, divided into an upper and a lower compartment by a partition"),
    "Consider the partition to be rigidly fixed so that it does not move. When equilibrium is achieved, the final temperature of the gases will be"),
  opts("550 K", "525 K", "513 K", "490 K"),
  ["D"], None)

q(12, "Thermodynamics",
  p(r"In the figure a container is shown to have a movable (without friction) piston on top. The container and the piston are all made of perfectly insulating material allowing no heat transfer between outside and inside the container. The container is divided into two compartments by a rigid partition made of a thermally conducting material that allows slow transfer of heat. The lower compartment of the container is filled with 2 moles of an ideal monatomic gas at 700 K and the upper compartment is filled with 2 moles of an ideal diatomic gas at 400 K. The heat capacities per mole of an ideal monatomic gas are \(C_V = \frac{3}{2}R\), \(C_P = \frac{5}{2}R\), and those for an ideal diatomic gas are \(C_V = \frac{5}{2}R\), \(C_P = \frac{7}{2}R\).",
    img(12, 6, (485, 625, 610, 850), "a container with a movable piston on top, divided into an upper and a lower compartment by a partition"),
    "Now consider the partition to be free to move without friction so that the pressure of gases in both compartments is the same. Then total work done by the gases till the time they achieve equilibrium will be"),
  opts("250 R", "200 R", "100 R", r"\(-100R\)"),
  ["D"], None)

at(7)

q(13, "Mechanical Properties of Fluids",
  p(r"A spray gun is shown in the figure where a piston pushes air out of a nozzle. A thin tube of uniform cross section is connected to the nozzle. The other end of the tube is in a small liquid container. As the piston pushes air through the nozzle, the liquid from the container rises into the nozzle and is sprayed out. For the spray gun shown, the radii of the piston and the nozzle are 20 mm and 1 mm, respectively. The upper end of the container is open to the atmosphere.",
    img(13, 7, (205, 340, 665, 475), "a spray gun: a piston in a horizontal cylinder pushed from the left, a narrow nozzle on the right with a spray, and a thin tube from the nozzle down into a small liquid container"),
    r"If the piston is pushed at a speed of 5 mm s<sup>&minus;1</sup>, the air comes out of the nozzle with a speed of"),
  opts(r"0.1 m s<sup>&minus;1</sup>", r"1 m s<sup>&minus;1</sup>", r"2 m s<sup>&minus;1</sup>", r"8 m s<sup>&minus;1</sup>"),
  ["C"], None)

q(14, "Mechanical Properties of Fluids",
  p(r"A spray gun is shown in the figure where a piston pushes air out of a nozzle. A thin tube of uniform cross section is connected to the nozzle. The other end of the tube is in a small liquid container. As the piston pushes air through the nozzle, the liquid from the container rises into the nozzle and is sprayed out. For the spray gun shown, the radii of the piston and the nozzle are 20 mm and 1 mm, respectively. The upper end of the container is open to the atmosphere.",
    img(14, 7, (205, 340, 665, 475), "a spray gun: a piston in a horizontal cylinder pushed from the left, a narrow nozzle on the right with a spray, and a thin tube from the nozzle down into a small liquid container"),
    r"If the density of air is \(\rho_a\) and that of the liquid \(\rho_\ell\), then for a given piston speed the rate (volume per unit time) at which the liquid is sprayed will be proportional to"),
  opts(r"\(\sqrt{\frac{\rho_a}{\rho_\ell}}\)", r"\(\sqrt{\rho_a \rho_\ell}\)", r"\(\sqrt{\frac{\rho_\ell}{\rho_a}}\)", r"\(\rho_\ell\)"),
  ["A"], None)

at(8)

q(15, "Moving Charges and Magnetism",
  p(r"The figure shows a circular loop of radius \(a\) with two long parallel wires (numbered 1 and 2) all in the plane of the paper. The distance of each wire from the centre of the loop is \(d\). The loop and the wires are carrying the same current \(I\). The current in the loop is in the counterclockwise direction if seen from above.",
    img(15, 8, (270, 370, 670, 640), "a circular loop of radius a between two long vertical parallel wires: wire 1 (with ends P at the bottom and Q at the top) on the left and wire 2 (with ends R at the bottom and S at the top) on the right, each at distance d from the centre of the loop"),
    r"When \(d \approx a\) but wires are not touching the loop, it is found that the net magnetic field on the axis of the loop is zero at a height \(h\) above the loop. In that case"),
  opts(r"current in wire 1 and wire 2 is the direction PQ and RS, respectively and \(h \approx a\)",
       r"current in wire 1 and wire 2 is the direction PQ and SR, respectively and \(h \approx a\)",
       r"current in wire 1 and wire 2 is the direction PQ and SR, respectively and \(h \approx 1.2a\)",
       r"current in wire 1 and wire 2 is the direction PQ and RS, respectively and \(h \approx 1.2a\)"),
  ["C"], None)

q(16, "Moving Charges and Magnetism",
  p(r"The figure shows a circular loop of radius \(a\) with two long parallel wires (numbered 1 and 2) all in the plane of the paper. The distance of each wire from the centre of the loop is \(d\). The loop and the wires are carrying the same current \(I\). The current in the loop is in the counterclockwise direction if seen from above.",
    img(16, 8, (270, 370, 670, 640), "a circular loop of radius a between two long vertical parallel wires: wire 1 (with ends P at the bottom and Q at the top) on the left and wire 2 (with ends R at the bottom and S at the top) on the right, each at distance d from the centre of the loop"),
    r"Consider \(d \gg a\), and the loop is rotated about its diameter parallel to the wires by 30&deg; from the position shown in the figure. If the currents in the wires are in the opposite directions, the torque on the loop at its new position will be (assume that the net field due to the wires is constant over the loop)"),
  opts(r"\(\frac{\mu_0 I^2 a^2}{d}\)", r"\(\frac{\mu_0 I^2 a^2}{2d}\)", r"\(\frac{\sqrt{3}\mu_0 I^2 a^2}{d}\)", r"\(\frac{\sqrt{3}\mu_0 I^2 a^2}{2d}\)"),
  ["B"], None)

at(9)

q(17, "Electric Charges and Fields",
  p(r"Four charges \(Q_1\), \(Q_2\), \(Q_3\) and \(Q_4\) of same magnitude are fixed along the \(x\) axis at \(x = -2a\), \(-a\), \(+a\) and \(+2a\), respectively. A positive charge \(q\) is placed on the positive \(y\) axis at a distance \(b \gt 0\). Four options of the signs of these charges are given in List I. The direction of the forces on the charge \(q\) is given in List II. Match List I with List II and select the correct answer using the code given below the lists.",
    img(17, 9, (330, 400, 890, 650), "the charges Q1, Q2, Q3 and Q4 on the x axis at (-2a, 0), (-a, 0), (+a, 0) and (+2a, 0), and the positive charge q on the y axis at (0, b)"),
    r"List I: P. \(Q_1, Q_2, Q_3, Q_4\) all positive; Q. \(Q_1, Q_2\) positive; \(Q_3, Q_4\) negative; R. \(Q_1, Q_4\) positive; \(Q_2, Q_3\) negative; S. \(Q_1, Q_3\) positive; \(Q_2, Q_4\) negative.",
    r"List II: 1. \(+x\); 2. \(-x\); 3. \(+y\); 4. \(-y\)."),
  opts("P-3, Q-1, R-4, S-2", "P-4, Q-2, R-3, S-1", "P-3, Q-1, R-2, S-4", "P-4, Q-2, R-1, S-3"),
  ["A"], None)

at(10)

q(18, "Ray Optics and Optical Instruments",
  p(r"Four combinations of two thin lenses are given in List I. The radius of curvature of all curved surfaces is \(r\) and the refractive index of all the lenses is 1.5. Match lens combinations in List I with their focal length in List II and select the correct answer using the code given below the lists.",
    r"List I:",
    img(18, 10, (140, 300, 290, 760), "four lens combinations labelled P, Q, R and S: P two biconvex lenses in contact; Q two biconcave lenses in contact; R a biconvex lens fitted in a rectangular block of glass with flat faces; S a biconcave lens next to a glass piece with a concave face"),
    r"List II: 1. \(2r\); 2. \(r/2\); 3. \(-r\); 4. \(r\)."),
  opts("P-1, Q-2, R-3, S-4", "P-2, Q-4, R-3, S-1", "P-4, Q-1, R-2, S-3", "P-2, Q-1, R-3, S-4"),
  ["B"], None)

at(11)

q(19, "Laws of Motion",
  p(r"A block of mass \(m_1 = 1\) kg another mass \(m_2 = 2\) kg, are placed together (see figure) on an inclined plane with angle of inclination \(\theta\). Various values of \(\theta\) are given in List I. The coefficient of friction between the block \(m_1\) and the plane is always zero. The coefficient of static and dynamic friction between the block \(m_2\) and the plane are equal to \(\mu = 0.3\). In List II expressions for the friction on block \(m_2\) are given. Match the correct expression of the friction in List II with the angles given in List I, and choose the correct option. The acceleration due to gravity is denoted by \(g\).",
    r"[Useful information: \(\tan(5.5^\circ) \approx 0.1\); \(\tan(11.5^\circ) \approx 0.2\); \(\tan(16.5^\circ) \approx 0.3\)]",
    img(19, 11, (460, 390, 690, 630), "blocks m1 and m2 placed together on an inclined plane of angle theta, with m1 above m2"),
    r"List I: P. \(\theta = 5^\circ\); Q. \(\theta = 10^\circ\); R. \(\theta = 15^\circ\); S. \(\theta = 20^\circ\).",
    r"List II: 1. \(m_2 g \sin\theta\); 2. \((m_1 + m_2) g \sin\theta\); 3. \(\mu m_2 g \cos\theta\); 4. \(\mu (m_1 + m_2) g \cos\theta\)."),
  opts("P-1, Q-1, R-1, S-3", "P-2, Q-2, R-2, S-3", "P-2, Q-2, R-2, S-4", "P-2, Q-2, R-3, S-3"),
  ["D"], None)

at(12)

q(20, "Mechanical Properties of Fluids",
  p(r"A person in a lift is holding a water jar, which has a small hole at the lower end of its side. When the lift is at rest, the water jet coming out of the hole hits the floor of the lift at a distance of 1.2 m from the person. In the following, state of the lift's motion is given in List I and the distance where the water jet hits the floor of the lift is given in List II. Match the statements from List I with those in List II and select the correct answer using the code given below the list.",
    "List I: P. Lift is accelerating vertically up. Q. Lift is accelerating vertically down with an acceleration less than the gravitational acceleration. R. Lift is moving vertically up with constant speed. S. Lift is falling freely.",
    r"List II: 1. \(d = 1.2\) m; 2. \(d \gt 1.2\) m; 3. \(d \lt 1.2\) m; 4. No water leaks out of the jar."),
  opts("P-2, Q-3, R-2, S-4", "P-2, Q-3, R-1, S-4", "P-1, Q-1, R-1, S-4", "P-2, Q-3, R-1, S-1"),
  ["C"], None)

paper.save()
