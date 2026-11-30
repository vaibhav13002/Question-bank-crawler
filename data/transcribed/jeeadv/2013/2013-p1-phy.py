"""JEE Advanced 2013 Paper 1, Physics (Q1 - Q20 as printed), from the official paper with answers printed under each question; solutions from Resonance's whole-paper solutions (Code 3, same questions in a different order)."""
from transcribe.kit import Paper, opts, p

paper = Paper("2013-p1-phy")
q, img, at = paper.q, paper.img, paper.at

at(1)

q(1, "Experimental Skills",
  p(r"The diameter of a cylinder is measured using a Vernier callipers with no zero error. It is found that the zero of the Vernier scale lies between 5.10 cm and 5.15 cm of the main scale. The Vernier scale has 50 divisions equivalent to 2.45 cm. The 24<sup>th</sup> division of the Vernier scale exactly coincides with one of the main scale divisions. The diameter of the cylinder is"),
  opts("5.112 cm", "5.124 cm", "5.136 cm", "5.148 cm"),
  ["B"],
  p(r"50 VSD = 2.45 cm",
    r"1 VSD \(= \frac{2.45}{50}\) cm = 0.049 cm",
    r"Least count of vernier = 1 MSD &minus; 1 VSD = 0.05 cm &minus; 0.049 cm = 0.001 cm",
    r"Thickness of the object = main scale reading + vernier scale reading &times; least count = 5.10 + (24)(0.001) = 5.124 cm."))

q(2, "Ray Optics and Optical Instruments",
  p(r"A ray of light travelling in the direction \(\frac{1}{2}(\hat{i} + \sqrt{3}\hat{j})\) is incident on a plane mirror. After reflection, it travels along the direction \(\frac{1}{2}(\hat{i} - \sqrt{3}\hat{j})\). The angle of incidence is"),
  opts(r"\(30^\circ\)", r"\(45^\circ\)", r"\(60^\circ\)", r"\(75^\circ\)"),
  ["A"],
  p("Angle between given rays is 120&deg; so angle of incidence is 30&deg;.",
    img(2, 5, (210, 990, 640, 1330), "the incident ray along (i + root 3 j)/2 and the reflected ray along (i - root 3 j)/2 meeting at the origin, with the angle of 30 degrees marked between the incident ray and the y-axis normal", src="sol")))

at(2)

q(3, "Wave Optics",
  p(r"In the Young's double slit experiment using a monochromatic light of wavelength \(\lambda\), the path difference (in terms of an integer \(n\)) corresponding to any point having half the peak intensity is"),
  opts(r"\((2n+1)\frac{\lambda}{2}\)", r"\((2n+1)\frac{\lambda}{4}\)", r"\((2n+1)\frac{\lambda}{8}\)", r"\((2n+1)\frac{\lambda}{16}\)"),
  ["B"],
  p(r"For half of maximum intensity",
    r"\(2I_0 = I_0 + I_0 + 2I_0\cos\theta\)",
    r"\(\theta\) (phase difference) \(= \frac{\pi}{2}, \frac{3\pi}{2}, \frac{5\pi}{2}, \ldots\)",
    r"Path difference is \(\frac{\lambda}{4}, \frac{3\lambda}{4}, \frac{5\lambda}{4}, \ldots \left(\frac{2n+1}{4}\lambda\right)\)"))

q(4, "Kinetic Theory",
  p(r"Two non-reactive monoatomic ideal gases have their atomic masses in the ratio 2 : 3. The ratio of their partial pressures, when enclosed in a vessel kept at a constant temperature, is 4 : 3. The ratio of their densities is"),
  opts("1 : 4", "1 : 2", "6 : 9", "8 : 9"),
  ["D"],
  p(r"\(P_1 = \frac{\rho_1 RT}{M_1}\) ...(i)",
    r"\(P_2 = \frac{\rho_2 RT}{M_2}\) ...(ii)",
    r"by (i) and (ii)",
    r"\(\frac{\rho_1}{\rho_2} = \frac{8}{9}\)"))

at(3)

q(5, "Thermal Properties of Matter",
  p(r"Two rectangular blocks, having identical dimensions, can be arranged either in configuration I or in configuration II as shown in the figure. One of the blocks has thermal conductivity \(\kappa\) and the other \(2\kappa\). The temperature difference between the ends along the <i>x</i>-axis is the same in both the configurations. It takes 9 s to transport a certain amount of heat from the hot end to the cold end in the configuration I. The time to transport the same amount of heat in the configuration II is",
    img(5, 3, (190, 640, 930, 910), "two blocks of equal size. Configuration I: blocks of conductivity kappa and 2 kappa placed side by side along the x-axis. Configuration II: the 2 kappa block stacked above the kappa block, both along the x-axis")),
  opts("2.0 s", "3.0 s", "4.5 s", "6.0 s"),
  ["A"],
  p(r"In configuration I the equivalent thermal resistance is \(\frac{3R}{2}\)",
    r"In configuration II the equivalent thermal resistance is \(\frac{R}{3}\)",
    r"Thermal resistance \(\propto\) time taken by heat flow from high temperature to low temperature"))

at(4)

q(6, "Dual Nature of Radiation and Matter",
  p(r"A pulse of light of duration 100 ns is absorbed completely by a small object initially at rest. Power of the pulse is 30 mW and the speed of light is \(3 \times 10^8\ \mathrm{m\,s^{-1}}\). The final momentum of the object is"),
  opts(r"\(0.3 \times 10^{-17}\) kg m s<sup>&minus;1</sup>", r"\(1.0 \times 10^{-17}\) kg m s<sup>&minus;1</sup>", r"\(3.0 \times 10^{-17}\) kg m s<sup>&minus;1</sup>", r"\(9.0 \times 10^{-17}\) kg m s<sup>&minus;1</sup>"),
  ["B"],
  p(r"Change in momentum \(= \frac{\text{power} \times \text{total time}}{\text{speed of light}} = \frac{P \times t}{c}\)",
    r"\(= 1.0 \times 10^{-17}\) kg m/s"))

q(7, "Work, Energy and Power",
  p(r"A particle of mass \(m\) is projected from the ground with an initial speed \(u_0\) at an angle \(\alpha\) with the horizontal. At the highest point of its trajectory, it makes a completely inelastic collision with another identical particle, which was thrown vertically upward from the ground with the same initial speed \(u_0\). The angle that the composite system makes with the horizontal immediately after the collision is"),
  opts(r"\(\frac{\pi}{4}\)", r"\(\frac{\pi}{4} + \alpha\)", r"\(\frac{\pi}{2} - \alpha\)", r"\(\frac{\pi}{2}\)"),
  ["A"],
  p("At the highest point",
    img(7, 2, (200, 740, 740, 880), "before the collision the first particle m moves horizontally with speed u0 cos alpha and the second particle m moves vertically upward with speed root(u0 squared minus 2gH); after the collision the combined mass 2m has horizontal velocity v1 and vertical velocity v2", src="sol"),
    r"\(v_1 = \frac{u_0\cos\alpha}{2}\) (by applying momentum conservation in horizontal direction)",
    r"\(v_2 = \frac{u_0\cos\alpha}{2}\) (by applying momentum conservation in vertical direction)",
    r"\(\left(H = \frac{u_0^2\sin^2\alpha}{2g}\right)\)",
    r"\(\theta = 45^\circ\)"))

at(5)

q(8, "Work, Energy and Power",
  p(r"The work done on a particle of mass \(m\) by a force, \(K\left[\frac{x}{(x^2+y^2)^{3/2}}\hat{i} + \frac{y}{(x^2+y^2)^{3/2}}\hat{j}\right]\) (\(K\) being a constant of appropriate dimensions), when the particle is taken from the point \((a, 0)\) to the point \((0, a)\) along a circular path of radius \(a\) about the origin in the \(x\)-\(y\) plane is"),
  opts(r"\(\frac{2K\pi}{a}\)", r"\(\frac{K\pi}{a}\)", r"\(\frac{K\pi}{2a}\)", "0"),
  ["D"],
  p(r"suppose \(x = r\cos\theta\), \(y = r\sin\theta\)",
    r"force on particle is \(\frac{K}{r^3}(r\cos\theta\,\hat{i} + r\sin\theta\,\hat{j})\)",
    "force is in radial direction so work done by this force along given path (circle) is zero."))

at(6)

q(9, "Mechanical Properties of Solids",
  p(r"One end of a horizontal thick copper wire of length \(2L\) and radius \(2R\) is welded to an end of another horizontal thin copper wire of length \(L\) and radius \(R\). When the arrangement is stretched by applying forces at two ends, the ratio of the elongation in the thin wire to that in the thick wire is"),
  opts("0.25", "0.50", "2.00", "4.00"),
  ["C"],
  p(r"\(Y = \frac{F/A}{\Delta\ell_1/L}\) ...(i)",
    r"\(Y = \frac{F/4A}{\Delta\ell_2/2L}\) ...(ii)",
    r"\(\frac{\Delta\ell_1}{\Delta\ell_2} = 2\)"))

q(10, "Ray Optics and Optical Instruments",
  p(r"The image of an object, formed by a plano-convex lens at a distance of 8 m behind the lens, is real and is one-third the size of the object. The wavelength of light inside the lens is \(\frac{2}{3}\) times the wavelength in free space. The radius of the curved surface of the lens is"),
  opts("1 m", "2 m", "3 m", "6 m"),
  ["C"],
  p(r"\(v = 8\) m \(\left(\text{magnification} = -\frac{1}{3} = \frac{v}{u}\right)\)",
    r"\(u = -24\) m",
    r"\(\frac{1}{f} = \left(\frac{3}{2} - 1\right)\left(\frac{1}{\infty} + \frac{1}{R}\right)\)",
    r"\(R = 3\) m"))

at(7)

q(11, "Waves",
  p(r"A horizontal stretched string, fixed at two ends, is vibrating in its fifth harmonic according to the equation, \(y(x, t) = (0.01\ \mathrm{m})\sin[(62.8\ \mathrm{m^{-1}})x]\cos[(628\ \mathrm{s^{-1}})t]\). Assuming \(\pi = 3.14\), the correct statement(s) is (are)"),
  opts("The number of nodes is 5.", "The length of the string is 0.25 m.", "The maximum displacement of the midpoint of the string, from its equilibrium position is 0.01 m.", "The fundamental frequency is 100 Hz."),
  ["B", "C"],
  p(r"(A) There are 5 complete loops. Total number of nodes = 6",
    r"(B) \(\omega = 628\ \mathrm{s^{-1}}\)",
    r"\(k = 62.8\ \mathrm{m^{-1}} = \frac{2\pi}{\lambda} \Rightarrow \lambda = \frac{1}{10}\)",
    r"\(v_w = \frac{\omega}{k} = \frac{628}{62.8} = 10\ \mathrm{m\,s^{-1}}\)",
    r"\(L = \frac{5\lambda}{2} = 0.25\)",
    r"(C) \(2A = 0.01\) = maximum amplitude of antinode",
    r"(D) \(f = \frac{v}{2\ell} = \frac{10}{2 \times 0.25} = 20\) Hz.",
    img(11, 10, (470, 510, 1050, 680), "a string fixed at both ends vibrating in five loops, with the equilibrium position shown as a dashed line", src="sol")),
  multi=True)

at(8)

q(12, "Mechanical Properties of Fluids",
  p(r"A solid sphere of radius \(R\) and density \(\rho\) is attached to one end of a mass-less spring of force constant \(k\). The other end of the spring is connected to another solid sphere of radius \(R\) and density \(3\rho\). The complete arrangement is placed in a liquid of density \(2\rho\) and is allowed to reach equilibrium. The correct statement(s) is (are)"),
  opts(r"the net elongation of the spring is \(\frac{4\pi R^3\rho g}{3k}\).", r"the net elongation of the spring is \(\frac{8\pi R^3\rho g}{3k}\).", "the light sphere is partially submerged.", "the light sphere is completely submerged."),
  ["A", "D"],
  p(img(12, 13, (140, 130, 480, 520), "the two spheres joined by a spring and completely immersed in the liquid, the lighter sphere above the heavier one", src="sol"),
    "On small sphere",
    r"\(\frac{4}{3}\pi R^3(\rho)g + kx = \frac{4}{3}\pi R^3(2\rho)g\) ..(i)",
    "on second sphere (large)",
    r"\(\frac{4}{3}\pi R^3(3\rho)g = \frac{4}{3}\pi R^3(2\rho)g + kx\) ...(ii)",
    "by equation (i) and (ii)",
    r"\(x = \frac{4\pi R^3\rho g}{3k}\)"),
  multi=True)

at(9)

q(13, "Moving Charges and Magnetism",
  p(r"A particle of mass \(M\) and positive charge \(Q\), moving with a constant velocity \(\vec{u}_1 = 4\hat{i}\ \mathrm{m\,s^{-1}}\), enters a region of uniform static magnetic field normal to the \(x\)-\(y\) plane. The region of the magnetic field extends from \(x = 0\) to \(x = L\) for all values of \(y\). After passing through this region, the particle emerges on the other side after 10 milliseconds with a velocity \(\vec{u}_2 = 2(\sqrt{3}\hat{i} + \hat{j})\ \mathrm{m\,s^{-1}}\). The correct statement(s) is (are)"),
  opts(r"The direction of the magnetic field is \(-z\) direction.", r"The direction of the magnetic field is \(+z\) direction.", r"The magnitude of the magnetic field \(\frac{50\pi M}{3Q}\) units.", r"The magnitude of the magnetic field is \(\frac{100\pi M}{3Q}\) units."),
  ["A", "C"],
  p("Component of final velocity of particle is in positive y direction.",
    "Centre of circle is present on positive y axis. so magnetic field is present in negative z-direction",
    "Angle of deviation is 30&deg; because",
    r"\(\tan\theta = \frac{v_y}{v_x} = \frac{1}{\sqrt{3}}\)",
    r"\(\theta = \frac{\pi}{6}\)",
    r"\(\omega t = \theta\)",
    r"\(\theta = \frac{QB}{M}t\)",
    r"\(B = \frac{M\theta}{Qt}\)",
    r"\(B = \left(\frac{50M\pi}{3Q}\right)\)"),
  multi=True)

at(10)

q(14, "Electric Charges and Fields",
  p(r"Two non-conducting solid spheres of radii \(R\) and \(2R\), having uniform volume charge densities \(\rho_1\) and \(\rho_2\) respectively, touch each other. The net electric field at a distance \(2R\) from the centre of the smaller sphere, along the line joining the centres of the spheres, is zero. The ratio \(\frac{\rho_1}{\rho_2}\) can be"),
  opts(r"\(-4\)", r"\(-\frac{32}{25}\)", r"\(\frac{32}{25}\)", "4"),
  ["B", "D"],
  p(img(14, 9, (140, 170, 530, 320), "the two touching spheres with centres C1 and C2 on a dashed line; point P lies a distance 2R to the right of C1 inside the larger sphere and point Q lies a distance 2R to the left of C1", src="sol"),
    "At point P",
    "If resultant electric field is zero then",
    r"\(\frac{KQ_1}{4R^2} = \frac{KQ_2}{8R^3}R\)",
    r"\(\frac{\rho_1}{\rho_2} = 4\)",
    "At point Q",
    "If resultant electric field is zero then",
    r"\(\frac{KQ_1}{4R^2} + \frac{KQ_2}{25R^2} = 0\)",
    r"\(\frac{\rho_1}{\rho_2} = -\frac{32}{25}\) (\(\rho_1\) must be negative)"),
  multi=True)

at(11)

q(15, "Electrostatic Potential and Capacitance",
  p(r"In the circuit shown in the figure, there are two parallel plate capacitors each of capacitance \(C\). The switch \(S_1\) is pressed first to fully charge the capacitor \(C_1\) and then released. The switch \(S_2\) is then pressed to charge the capacitor \(C_2\). After some time, \(S_2\) is released and then \(S_3\) is pressed. After some time,",
    img(15, 11, (200, 470, 800, 690), "a circuit with a 2V0 battery, capacitors C1 and C2 and a V0 battery in parallel branches, joined to the top wire through switches S1, S2 and S3 respectively")),
  opts(r"the charge on the upper plate of \(C_1\) is \(2CV_0\).", r"the charge on the upper plate of \(C_1\) is \(CV_0\).", r"the charge on the upper plate of \(C_2\) is 0.", r"the charge on the upper plate of \(C_2\) is \(-CV_0\)."),
  ["B", "D"],
  p(r"When switch \(S_1\) is released charge on \(C_1\) is \(2CV_0\) (on upper plate)",
    r"When switch \(S_2\) is released charge on \(C_1\) is \(CV_0\) (on upper plate) and charge on \(C_2\) is \(CV_0\) (on upper plate)",
    r"When switch \(S_3\) is released charge on \(C_1\) is \(CV_0\) (on upper plate) and charge on \(C_2\) is \(-CV_0\) (on upper plate)"),
  multi=True)

at(12)

q(16, "Dual Nature of Radiation and Matter",
  p(r"The work functions of Silver and Sodium are 4.6 and 2.3 eV, respectively. The ratio of the slope of the stopping potential versus frequency plot for Silver to that of Sodium is"),
  [], {"value": 1, "tolerance": 0},
  p(r"\(KE_{max} = h\nu - \phi\)",
    r"\(eV_{st} = h\nu - \phi\)",
    r"\(V_{st} = \left(\frac{h}{e}\right)\nu - \frac{\phi}{e}\)",
    r"\(y = mx + C\)",
    img(16, 15, (140, 90, 400, 380), "graph of stopping potential V_st against frequency: zero up to a threshold frequency, then a straight line rising with slope h/e", src="sol"),
    r"So slope will be \(\left(\frac{h}{e}\right)\), and it will be same for both the metals.",
    "So ratio of the slopes = 1"))

q(17, "Nuclei",
  p(r"A freshly prepared sample of a radioisotope of half-life 1386 s has activity \(10^3\) disintegrations per second. Given that \(\ln 2 = 0.693\), the fraction of the initial number of nuclei (expressed in nearest integer percentage) that will decay in the first 80 s after preparation of the sample is"),
  [], {"value": 4, "tolerance": 0},
  p(r"\(\lambda = \frac{0.693}{1386} = 5 \times 10^{-4}\)",
    r"Number decayed \(= N_0 - N(t)\)",
    r"% age decayed \(= \frac{N_0 - N(t)}{N_0} \times 100\)",
    r"\(= (1 - e^{-\lambda t}) \times 100\)",
    r"\(\approx \lambda t \times 100\)",
    r"\(= 5 \times 10^{-4} \times 80 \times 100\)",
    r"\(= 4\)"))

at(13)

q(18, "Work, Energy and Power",
  p(r"A particle of mass 0.2 kg is moving in one dimension under a force that delivers a constant power 0.5 W to the particle. If the initial speed (in m s<sup>&minus;1</sup>) of the particle is zero, the speed (in m s<sup>&minus;1</sup>) after 5 s is"),
  [], {"value": 5, "tolerance": 0},
  p(r"\(E = P\cdot t = 0.5\,\mathrm{W} \times 5\,\mathrm{s} = 2.5\ \mathrm{J} = \frac{1}{2}mv^2 \Rightarrow v = 5\) m/s"))

q(19, "System of Particles and Rotational Motion",
  p(r"A uniform circular disc of mass 50 kg and radius 0.4 m is rotating with an angular velocity of 10 rad s<sup>&minus;1</sup> about its own axis, which is vertical. Two uniform circular rings, each of mass 6.25 kg and radius 0.2 m, are gently placed symmetrically on the disc in such a manner that they are touching each other along the axis of the disc and are horizontal. Assume that the friction is large enough such that the rings are at rest relative to the disc and the system rotates about the original axis. The new angular velocity (in rad s<sup>&minus;1</sup>) of the system is"),
  [], {"value": 8, "tolerance": 0},
  p(img(19, 14, (140, 770, 980, 1010), "the disc rotating with angular velocity 10 rad/s and moment of inertia 4 kg m squared, and the disc with the two rings placed on it, rotating with angular velocity omega 2; the rings have moment of inertia 0.5 kg m squared and the whole system 5 kg m squared", src="sol"),
    r"\(I_1\omega_1 = I_2\omega_2\)",
    r"\(\omega_2 = \frac{I_1}{I_2}\omega_1 = \frac{4}{5} \times 10\) rad/s = 8 rad/s"))

at(14)

q(20, "Work, Energy and Power",
  p(r"A bob of mass \(m\), suspended by a string of length \(l_1\), is given a minimum velocity required to complete a full circle in the vertical plane. At the highest point, it collides elastically with another bob of mass \(m\) suspended by a string of length \(l_2\), which is initially at rest. Both the strings are mass-less and inextensible. If the second bob, after collision acquires the minimum speed required to complete a full circle in the vertical plane, the ratio \(\frac{l_1}{l_2}\) is"),
  [], {"value": 5, "tolerance": 0},
  p(img(20, 16, (140, 100, 330, 490), "the first bob moving in a vertical circle of radius l1 with speed root(5 g l1) at the bottom and root(g l1) at the top, where it collides with the second bob, which then moves in a vertical circle of radius l2 starting with speed root(5 g l2)", src="sol"),
    "To complete the vertical circle",
    r"\(\sqrt{g\ell_1} = \sqrt{5g\ell_2}\)",
    r"\(\frac{\ell_1}{\ell_2} = 5\)"))

paper.save()
