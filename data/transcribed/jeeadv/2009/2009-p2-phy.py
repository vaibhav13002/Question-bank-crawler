"""JEE Advanced 2009 Paper 2, Physics (Q39 - Q57 as printed), from the archived official paper with answers.

Skipped (matrix-match grid, no options): Q48, Q49."""
from transcribe.kit import Paper, opts, p

paper = Paper("2009-p2-phy")
q, img, at = paper.q, paper.img, paper.at

at(11)

q(39, "Oscillations",
  p(r"The mass \(M\) shown in the figure oscillates in simple harmonic motion with amplitude \(A\). The amplitude of the point P is",
    img(39, 11, (270, 335, 635, 455), "a mass M on a horizontal surface attached to a wall through two springs in series, k1 on the left and k2 on the right, with the point P joining the two springs", level=235)),
  opts(r"\(\frac{k_1 A}{k_2}\)", r"\(\frac{k_2 A}{k_1}\)", r"\(\frac{k_1 A}{k_1 + k_2}\)", r"\(\frac{k_2 A}{k_1 + k_2}\)"),
  ["D"], None)

q(40, "Laws of Motion",
  p(r"A piece of wire is bent in the shape of a parabola \(y = kx^2\) (y-axis vertical) with a bead of mass \(m\) on it. The bead can slide on the wire without friction. It stays at the lowest point of the parabola when the wire is at rest. The wire is now accelerated parallel to the x-axis with a constant acceleration \(a\). The distance of the new equilibrium position of the bead, where the bead can stay at rest with respect to the wire, from the y-axis is"),
  opts(r"\(\frac{a}{gk}\)", r"\(\frac{a}{2gk}\)", r"\(\frac{2a}{gk}\)", r"\(\frac{a}{4gk}\)"),
  ["B"], None)

q(41, "Dual Nature of Radiation and Matter",
  p(r"Photoelectric effect experiments are performed using three different metal plates p, q and r having work functions \(\phi_p = 2.0\) eV, \(\phi_q = 2.5\) eV and \(\phi_r = 3.0\) eV, respectively. A light beam containing wavelengths of 550 nm, 450 nm and 350 nm with equal intensities illuminates each of the plates. The correct I-V graph for the experiment is",
    "[Take \\(hc = 1240\\) eV nm]"),
  opts(img(41, 11, (180, 1085, 375, 1255), "I-V curves for plates p, q, r with the same stopping potential for all but saturation currents in the order p above q above r"),
       img(41, 11, (520, 1085, 725, 1255), "I-V curves for plates p, q, r with the same saturation current and stopping potentials in the order p, q, r from the most negative to the least negative"),
       img(41, 11, (180, 1275, 375, 1445), "I-V curves for plates p, q, r with the same stopping potential for all but saturation currents in the order r above q above p"),
       img(41, 11, (520, 1275, 725, 1445), "I-V curves for plates p, q, r with the same saturation current and stopping potentials in the order r, q, p from the most negative to the least negative")),
  ["A"], None)

at(12)

q(42, "Oscillations",
  p(r"A uniform rod of length \(L\) and mass \(M\) is pivoted at the centre. Its two ends are attached to two springs of equal spring constants \(k\). The springs are fixed to rigid supports as shown in the figure, and the rod is free to oscillate in the horizontal plane. The rod is gently pushed through a small angle \(\theta\) in one direction and released. The frequency of oscillation is",
    img(42, 12, (390, 180, 570, 340), "a rod pivoted at its centre with its upper end attached to a spring fixed to a left support and its lower end attached to a spring fixed to a right support")),
  opts(r"\(\frac{1}{2\pi}\sqrt{\frac{2k}{M}}\)", r"\(\frac{1}{2\pi}\sqrt{\frac{k}{M}}\)", r"\(\frac{1}{2\pi}\sqrt{\frac{6k}{M}}\)", r"\(\frac{1}{2\pi}\sqrt{\frac{24k}{M}}\)"),
  ["C"], None)

q(43, "Electromagnetic Induction",
  p(r"Two metallic rings A and B, identical in shape and size but having different resistivities \(\rho_A\) and \(\rho_B\), are kept on top of two identical solenoids as shown in the figure. When current \(I\) is switched on in both the solenoids in identical manner, the rings A and B jump to heights \(h_A\) and \(h_B\), respectively, with \(h_A \gt h_B\). The possible relation(s) between their resistivities and their masses \(m_A\) and \(m_B\) is(are)",
    img(43, 12, (385, 840, 555, 1005), "two identical vertical solenoids side by side carrying current I, with metallic rings A and B resting on top of them")),
  opts(r"\(\rho_A \gt \rho_B\) and \(m_A = m_B\)", r"\(\rho_A \lt \rho_B\) and \(m_A = m_B\)", r"\(\rho_A \gt \rho_B\) and \(m_A \gt m_B\)", r"\(\rho_A \lt \rho_B\) and \(m_A \lt m_B\)"),
  ["B", "D"], None, multi=True)

q(44, "Waves",
  p("A student performed the experiment to measure the speed of sound in air using resonance air-column method. Two resonances in the air-column were obtained by lowering the water level. The resonance with the shorter air-column is the first resonance and that with the longer air-column is the second resonance. Then,"),
  opts("the intensity of the sound heard at the first resonance was more than that at the second resonance",
       "the prongs of the tuning fork were kept in a horizontal plane above the resonance tube",
       "the amplitude of vibration of the ends of the prongs is typically around 1 cm",
       "the length of the air-column at the first resonance was somewhat shorter than 1/4th of the wavelength of the sound in air"),
  ["A", "D"], None, multi=True)

at(13)

q(45, "Thermodynamics",
  p(r"The figure shows the \(P\)-\(V\) plot of an ideal gas taken through a cycle ABCDA. The part ABC is a semi-circle and CDA is half of an ellipse. Then,",
    img(45, 13, (360, 130, 590, 345), "a P-V diagram of a closed cycle: a semicircle through A at the top, B on the right and C at the bottom, and a half ellipse C, D (left), A, traversed clockwise; the axes are marked 1, 2, 3")),
  opts(r"the process during the path A \(\rightarrow\) B is isothermal",
       r"heat flows out of the gas during the path B \(\rightarrow\) C \(\rightarrow\) D",
       r"work done during the path A \(\rightarrow\) B \(\rightarrow\) C is zero",
       "positive work is done by the gas in the cycle ABCDA"),
  ["B", "D"], None, multi=True)

q(46, "Gravitation",
  p(r"Under the influence of the Coulomb field of charge \(+Q\), a charge \(-q\) is moving around it in an elliptical orbit. Find out the correct statement(s)."),
  opts(r"The angular momentum of the charge \(-q\) is constant",
       r"The linear momentum of the charge \(-q\) is constant",
       r"The angular velocity of the charge \(-q\) is constant",
       r"The linear speed of the charge \(-q\) is constant"),
  ["A"], None, multi=True)

q(47, "System of Particles and Rotational Motion",
  p("A sphere is rolling without slipping on a fixed horizontal plane surface. In the figure, A is the point of contact, B is the centre of the sphere and C is its topmost point. Then,",
    img(47, 13, (365, 955, 630, 1090), "a sphere rolling to the right on a horizontal plane, with A the point of contact, B the centre and C the topmost point")),
  opts(r"\(\vec{V}_C - \vec{V}_A = 2(\vec{V}_B - \vec{V}_C)\)",
       r"\(\vec{V}_C - \vec{V}_B = \vec{V}_B - \vec{V}_A\)",
       r"\(|\vec{V}_C - \vec{V}_A| = 2|\vec{V}_B - \vec{V}_C|\)",
       r"\(|\vec{V}_C - \vec{V}_A| = 4|\vec{V}_B|\)"),
  ["B", "C"], None, multi=True)

at(16)

q(50, "Thermal Properties of Matter",
  p(r"A metal rod AB of length \(10x\) has its one end A in ice at \(0^\circ\)C and the other end B in water at \(100^\circ\)C. If a point P on the rod is maintained at \(400^\circ\)C, then it is found that equal amounts of water and ice evaporate and melt per unit time. The latent heat of evaporation of water is 540 cal/g and latent heat of melting of ice is 80 cal/g. If the point P is at a distance of \(\lambda x\) from the ice end A, find the value of \(\lambda\).",
    "[Neglect any heat loss to the surrounding.]"),
  [], {"value": 9, "tolerance": 0}, None)

q(51, "Mechanical Properties of Fluids",
  p(r"A cylindrical vessel of height 500 mm has an orifice (small hole) at its bottom. The orifice is initially closed and water is filled in it up to height \(H\). Now the top is completely sealed with a cap and the orifice at the bottom is opened. Some water comes out from the orifice and the water level in the vessel becomes steady with height of water column being 200 mm. Find the fall in height (<b>in mm</b>) of water level due to opening of the orifice.",
    r"[Take atmospheric pressure = \(1.0 \times 10^5\) N/m<sup>2</sup>, density of water = 1000 kg/m<sup>3</sup> and \(g = 10\) m/s<sup>2</sup>. Neglect any effect of surface tension.]"),
  [], {"value": 6, "tolerance": 0}, None)

q(52, "Mechanical Properties of Fluids",
  p(r"Two soap bubbles A and B are kept in a closed chamber where the air is maintained at pressure 8 N/m<sup>2</sup>. The radii of bubbles A and B are 2 cm and 4 cm, respectively. Surface tension of the soap-water used to make bubbles is 0.04 N/m. Find the ratio \(n_B/n_A\), where \(n_A\) and \(n_B\) are the number of moles of air in bubbles A and B, respectively. [Neglect the effect of gravity.]"),
  [], {"value": 6, "tolerance": 0}, None)

q(53, "Work, Energy and Power",
  p(r"Three objects A, B and C are kept in a straight line on a frictionless horizontal surface. These have masses \(m\), \(2m\) and \(m\), respectively. The object A moves towards B with a speed 9 m/s and makes an elastic collision with it. Thereafter, B makes completely inelastic collision with C. All motions occur on the same straight line. Find the final speed (<b>in m/s</b>) of the object C.",
    img(53, 16, (405, 1490, 555, 1545), "three blocks in a line on a horizontal surface: A of mass m, B of mass 2m and C of mass m")),
  [], {"value": 4, "tolerance": 0}, None)

at(17)

q(54, "Moving Charges and Magnetism",
  p(r"A steady current \(I\) goes through a wire loop PQR having shape of a right angle triangle with PQ = 3\(x\), PR = 4\(x\) and QR = 5\(x\). If the magnitude of the magnetic field at P due to this loop is \(k\left(\frac{\mu_0 I}{48\pi x}\right)\), find the value of \(k\)."),
  [], {"value": 7, "tolerance": 0}, None)

q(55, "Work, Energy and Power",
  p(r"A light inextensible string that goes over a smooth fixed pulley as shown in the figure connects two blocks of masses 0.36 kg and 0.72 kg. Taking \(g = 10\) m/s<sup>2</sup>, find the work done (<b>in joules</b>) by the string on the block of mass 0.36 kg during the first second after the system is released from rest.",
    img(55, 17, (435, 345, 505, 465), "a string over a fixed pulley with a small block hanging on the left and a larger block hanging on the right")),
  [], {"value": 8, "tolerance": 0}, None)

q(56, "Electric Charges and Fields",
  p(r"A solid sphere of radius \(R\) has a charge \(Q\) distributed in its volume with a charge density \(\rho = \kappa r^a\), where \(\kappa\) and \(a\) are constants and \(r\) is the distance from its centre. If the electric field at \(r = \frac{R}{2}\) is \(\frac{1}{8}\) times that at \(r = R\), find the value of \(a\)."),
  [], {"value": 2, "tolerance": 0}, None)

q(57, "Waves",
  p("A 20 cm long string, having a mass of 1.0 g, is fixed at both the ends. The tension in the string is 0.5 N. The string is set into vibrations using an external vibrator of frequency 100 Hz. Find the separation (<b>in cm</b>) between the successive nodes on the string."),
  [], {"value": 5, "tolerance": 0}, None)

paper.save()
