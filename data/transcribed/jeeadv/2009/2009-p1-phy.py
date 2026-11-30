"""JEE Advanced 2009 Paper 1, Physics (Q41 - Q58 as printed), from the archived official paper with answers.

Skipped (matrix-match grid, no options): Q59, Q60."""
from transcribe.kit import Paper, opts, p

paper = Paper("2009-p1-phy")
q, img, at = paper.q, paper.img, paper.at

at(12)

q(41, "Electric Charges and Fields",
  p(r"Three concentric metallic spherical shells of radii \(R\), \(2R\), \(3R\), are given charges \(Q_1, Q_2, Q_3\), respectively. It is found that the surface charge densities on the outer surfaces of the shells are equal. Then, the ratio of the charges given to the shells, \(Q_1 : Q_2 : Q_3\), is"),
  opts(r"\(1:2:3\)", r"\(1:3:5\)", r"\(1:4:9\)", r"\(1:8:18\)"),
  ["B"], None)

q(42, "Laws of Motion",
  p(r"A block of base 10 cm \(\times\) 10 cm and height 15 cm is kept on an inclined plane. The coefficient of friction between them is \(\sqrt{3}\). The inclination \(\theta\) of this inclined plane from the horizontal plane is gradually increased from \(0^\circ\). Then"),
  opts(r"at \(\theta = 30^\circ\), the block will start sliding down the plane",
       r"the block will remain at rest on the plane up to certain \(\theta\) and then it will topple",
       r"at \(\theta = 60^\circ\), the block will start sliding down the plane and continue to do so at higher angles",
       r"at \(\theta = 60^\circ\), the block will start sliding down the plane and on further increasing \(\theta\), it will topple at certain \(\theta\)"),
  ["B"], None)

q(43, "Ray Optics and Optical Instruments",
  p(r"A ball is dropped from a height of 20 m above the surface of water in a lake. The refractive index of water is 4/3. A fish inside the lake, in the line of fall of the ball, is looking at the ball. At an instant, when the ball is 12.8 m above the water surface, the fish sees the speed of ball as [Take \(g = 10\) m/s<sup>2</sup>.]"),
  opts("9 m/s", "12 m/s", "16 m/s", "21.33 m/s"),
  ["C"], None)

q(44, "System of Particles and Rotational Motion",
  p(r"Look at the drawing given in the figure which has been drawn with ink of uniform line-thickness. The mass of ink used to draw each of the two inner circles, and each of the two line segments is \(m\). The mass of the ink used to draw the outer circle is \(6m\). The coordinates of the centres of the different parts are: outer circle \((0, 0)\), left inner circle \((-a, a)\), right inner circle \((a, a)\), vertical line \((0, 0)\) and horizontal line \((0, -a)\). The \(y\)-coordinate of the centre of mass of the ink in this drawing is",
    img(44, 12, (395, 1240, 600, 1405), "a large outer circle drawn like a face, with two small circles as eyes, a vertical line between them and a short horizontal line below; the y axis passes through the centre and the x axis is marked on the right")),
  opts(r"\(\frac{a}{10}\)", r"\(\frac{a}{8}\)", r"\(\frac{a}{12}\)", r"\(\frac{a}{3}\)"),
  ["A"], None)

at(13)

q(45, "System of Particles and Rotational Motion",
  p(r"Two small particles of equal masses start moving in opposite directions from a point A in a horizontal circular orbit. Their tangential velocities are \(v\) and \(2v\), respectively, as shown in the figure. Between collisions, the particles move with constant speeds. After making how many elastic collisions, other than that at A, these two particles will again reach the point A?",
    img(45, 13, (395, 175, 540, 335), "a horizontal circle with point A at the top; two particles at A move in opposite directions with speeds v (left) and 2v (right)")),
  opts("4", "3", "2", "1"),
  ["C"], None)

q(46, "Electromagnetic Induction",
  p(r"The figure shows certain wire segments joined together to form a coplanar loop. The loop is placed in a perpendicular magnetic field in the direction going into the plane of the figure. The magnitude of the field increases with time. \(I_1\) and \(I_2\) are the currents in the segments ab and cd. Then,",
    img(46, 13, (320, 625, 590, 845), "a square wire loop formed of an outer and an inner segment, with the points c and d at the top outer corners and a and b at the top inner corners; the field is directed into the page")),
  opts(r"\(I_1 > I_2\)", r"\(I_1 \lt I_2\)",
       r"\(I_1\) is in the direction ba and \(I_2\) is in the direction cd",
       r"\(I_1\) is in the direction ab and \(I_2\) is in the direction dc"),
  ["D"], None)

q(47, "Electric Charges and Fields",
  p(r"A disk of radius \(a/4\) having a uniformly distributed charge 6C is placed in the \(x\)-\(y\) plane with its centre at \((-a/2, 0, 0)\). A rod of length \(a\) carrying a uniformly distributed charge 8C is placed on the \(x\)-axis from \(x = a/4\) to \(x = 5a/4\). Two point charges \(-7\)C and 3C are placed at \((a/4, -a/4, 0)\) and \((-3a/4, 3a/4, 0)\), respectively. Consider a cubical surface formed by six surfaces \(x = \pm a/2\), \(y = \pm a/2\), \(z = \pm a/2\). The electric flux through this cubical surface is",
    img(47, 13, (340, 1265, 645, 1440), "the cube's cross-section square centred at the origin with a disk on the left on the x-axis, a rod along the positive x-axis, and two point charges shown as dots")),
  opts(r"\(\frac{-2C}{\varepsilon_0}\)", r"\(\frac{2C}{\varepsilon_0}\)", r"\(\frac{10C}{\varepsilon_0}\)", r"\(\frac{12C}{\varepsilon_0}\)"),
  ["A"], None)

at(14)

q(48, "Oscillations",
  p(r"The \(x\)-\(t\) graph of a particle undergoing simple harmonic motion is shown below. The acceleration of the particle at \(t = 4/3\) s is",
    img(48, 14, (365, 120, 620, 290), "a sine-like x-t graph with amplitude 1 cm, crossing zero at t = 4 s and t = 8 s, with the axis marked to 12 s")),
  opts(r"\(\frac{\sqrt{3}}{32}\pi^2\) cm/s<sup>2</sup>", r"\(\frac{-\pi^2}{32}\) cm/s<sup>2</sup>", r"\(\frac{\pi^2}{32}\) cm/s<sup>2</sup>", r"\(-\frac{\sqrt{3}}{32}\pi^2\) cm/s<sup>2</sup>"),
  ["D"], None)

q(49, "System of Particles and Rotational Motion",
  p(r"If the resultant of all the external forces acting on a system of particles is zero, then from an inertial frame, one can surely say that"),
  opts("linear momentum of the system does not change in time",
       "kinetic energy of the system does not change in time",
       "angular momentum of the system does not change in time",
       "potential energy of the system does not change in time"),
  ["A"], None, multi=True)

q(50, "Experimental Skills",
  p(r"A student performed the experiment of determination of focal length of a concave mirror by u-v method using an optical bench of length 1.5 meter. The focal length of the mirror used is 24 cm. The maximum error in the location of the image can be 0.2 cm. The 5 sets of (u, v) values recorded by the student (in cm) are: (42, 56), (48, 48), (60, 40), (66, 33), (78, 39). The data set(s) that <b>cannot</b> come from experiment and is (are) incorrectly recorded, is (are)"),
  opts("(42, 56)", "(48, 48)", "(66, 33)", "(78, 39)"),
  ["C", "D"], None, multi=True)

at(15)

q(51, "Current Electricity",
  p(r"For the circuit shown in the figure",
    img(51, 15, (300, 115, 640, 295), "a 24 V battery driving current I through R1 = 2 kilo-ohm in series with a parallel combination of R2 = 6 kilo-ohm and RL = 1.5 kilo-ohm")),
  opts(r"the current \(I\) through the battery is 7.5 mA", r"the potential difference across \(R_L\) is 18 V",
       r"ratio of powers dissipated in \(R_1\) and \(R_2\) is 3",
       r"if \(R_1\) and \(R_2\) are interchanged, magnitude of the power dissipated in \(R_L\) will decrease by a factor of 9"),
  ["A", "D"], None, multi=True)

q(52, "Kinetic Theory",
  p(r"\(C_v\) and \(C_p\) denote the molar specific heat capacities of a gas at constant volume and constant pressure, respectively. Then"),
  opts(r"\(C_p - C_v\) is larger for a diatomic ideal gas than for a monoatomic ideal gas",
       r"\(C_p + C_v\) is larger for a diatomic ideal gas than for a monoatomic ideal gas",
       r"\(C_p / C_v\) is larger for a diatomic ideal gas than for a monoatomic ideal gas",
       r"\(C_p \cdot C_v\) is larger for a diatomic ideal gas than for a monoatomic ideal gas"),
  ["B", "D"], None, multi=True)

PARA_A = (r"Scientists are working hard to develop nuclear fusion reactor. Nuclei of heavy hydrogen, \(^2_1\mathrm{H}\), known as deuteron and denoted by D, can be thought of as a candidate for fusion reactor. The D-D reaction is \(^2_1\mathrm{H} + {}^2_1\mathrm{H} \rightarrow {}^3_2\mathrm{He} + n + \text{energy}\). In the core of fusion reactor, a gas of heavy hydrogen is fully ionized into deuteron nuclei and electrons. This collection of \(^2_1\mathrm{H}\) nuclei and electrons is known as plasma. The nuclei move randomly in the reactor core and occasionally come close enough for nuclear fusion to take place. Usually, the temperatures in the reactor core are too high and no material wall can be used to confine the plasma. Special techniques are used which confine the plasma for a time \(t_0\) before the particles fly away from the core. If \(n\) is the density (number/volume) of deuterons, the product \(nt_0\) is called Lawson number. In one of the criteria, a reactor is termed successful if Lawson number is greater than \(5 \times 10^{14}\) s/cm<sup>3</sup>.",
          r"It may be helpful to use the following: Boltzmann constant \(k = 8.6 \times 10^{-5}\) eV/K; \(\frac{e^2}{4\pi\varepsilon_0} = 1.44 \times 10^{-9}\) eVm.")

q(53, "Nuclei",
  p(*PARA_A, "In the core of nuclear fusion reactor, the gas becomes plasma because of"),
  opts("strong nuclear force acting between the deuterons", "Coulomb force acting between the deuterons",
       "Coulomb force acting between deuteron-electron pairs", "the high temperature maintained inside the reactor core"),
  ["D"], None)

at(16)

q(54, "Nuclei",
  p(*PARA_A, r"Assume that two deuteron nuclei in the core of fusion reactor at temperature \(T\) are moving towards each other, each with kinetic energy \(1.5\,kT\), when the separation between them is large enough to neglect Coulomb potential energy. Also neglect any interaction from other particles in the core. The minimum temperature \(T\) required for them to reach a separation of \(4 \times 10^{-15}\) m is in the range"),
  opts(r"\(1.0 \times 10^9\) K \(\lt T \lt 2.0 \times 10^9\) K", r"\(2.0 \times 10^9\) K \(\lt T \lt 3.0 \times 10^9\) K",
       r"\(3.0 \times 10^9\) K \(\lt T \lt 4.0 \times 10^9\) K", r"\(4.0 \times 10^9\) K \(\lt T \lt 5.0 \times 10^9\) K"),
  ["A"], None)

q(55, "Nuclei",
  p(*PARA_A, r"Results of calculations for four different designs of a fusion reactor using D-D reaction are given below. Which of these is most promising based on Lawson criterion?"),
  opts(r"deuteron density \(= 2.0 \times 10^{12}\) cm<sup>&minus;3</sup>, confinement time \(= 5.0 \times 10^{-3}\) s",
       r"deuteron density \(= 8.0 \times 10^{14}\) cm<sup>&minus;3</sup>, confinement time \(= 9.0 \times 10^{-1}\) s",
       r"deuteron density \(= 4.0 \times 10^{23}\) cm<sup>&minus;3</sup>, confinement time \(= 1.0 \times 10^{-11}\) s",
       r"deuteron density \(= 1.0 \times 10^{24}\) cm<sup>&minus;3</sup>, confinement time \(= 4.0 \times 10^{-12}\) s"),
  ["B"], None)

PARA_B = (r"When a particle is restricted to move along \(x\)-axis between \(x = 0\) and \(x = a\), where \(a\) is of nanometer dimension, its energy can take only certain specific values. The allowed energies of the particle moving in such a restricted region, correspond to the formation of standing waves with nodes at its ends \(x = 0\) and \(x = a\). The wavelength of this standing wave is related to the linear momentum \(p\) of the particle according to the de Broglie relation. The energy of the particle of mass \(m\) is related to its linear momentum as \(E = \frac{p^2}{2m}\). Thus, the energy of the particle can be denoted by a quantum number '\(n\)' taking values 1, 2, 3, ... (\(n = 1\), called the ground state) corresponding to the number of loops in the standing wave.",
          r"Use the model described above to answer the following three questions for a particle moving in the line \(x = 0\) to \(x = a\). Take \(h = 6.6 \times 10^{-34}\) J s and \(e = 1.6 \times 10^{-19}\) C.")

q(56, "Dual Nature of Radiation and Matter",
  p(*PARA_B, r"The allowed energy for the particle for a particular value of \(n\) is proportional to"),
  opts(r"\(a^{-2}\)", r"\(a^{-3/2}\)", r"\(a^{-1}\)", r"\(a^{2}\)"),
  ["A"], None)

at(17)

q(57, "Dual Nature of Radiation and Matter",
  p(*PARA_B, r"If the mass of the particle is \(m = 1.0 \times 10^{-30}\) kg and \(a = 6.6\) nm, the energy of the particle in its ground state is closest to"),
  opts("0.8 meV", "8 meV", "80 meV", "800 meV"),
  ["B"], None)

q(58, "Dual Nature of Radiation and Matter",
  p(*PARA_B, r"The speed of the particle, that can take discrete values, is proportional to"),
  opts(r"\(n^{-3/2}\)", r"\(n^{-1}\)", r"\(n^{1/2}\)", r"\(n\)"),
  ["D"], None)

paper.save()
