"""JEE Advanced 2008 Paper 1, Physics (Q24 - Q46 as printed), from the archived official paper with answers."""
from transcribe.kit import Paper, opts, p

paper = Paper("2008-p1-phy")
q, img, at = paper.q, paper.img, paper.at

AR = opts("STATEMENT-1 is True, STATEMENT-2 is True; STATEMENT-2 is a correct explanation for STATEMENT-1",
          "STATEMENT-1 is True, STATEMENT-2 is True; STATEMENT-2 is NOT a correct explanation for STATEMENT-1",
          "STATEMENT-1 is True, STATEMENT-2 is False",
          "STATEMENT-1 is False, STATEMENT-2 is True")

at(8)

q(24, "Experimental Skills",
  p("Students I, II and III perform an experiment for measuring the acceleration due to gravity (g) using a simple pendulum. They use different lengths of the pendulum and/or record time for different number of oscillations. The observations are shown in the table.",
    "Least count for length = 0.1 cm",
    "Least count for time = 0.1 s",
    '<table><tr><th>Student</th><th>Length of the pendulum (cm)</th><th>Number of oscillations (n)</th><th>Total time for (n) oscillations (s)</th><th>Time period (s)</th></tr>'
    '<tr><td>I</td><td>64.0</td><td>8</td><td>128.0</td><td>16.0</td></tr>'
    '<tr><td>II</td><td>64.0</td><td>4</td><td>64.0</td><td>16.0</td></tr>'
    '<tr><td>III</td><td>20.0</td><td>4</td><td>36.0</td><td>9.0</td></tr></table>',
    r"If \(E_I\), \(E_{II}\) and \(E_{III}\) are the percentage errors in g, i.e., \(\left(\frac{\Delta g}{g} \times 100\right)\) for students I, II and III, respectively,"),
  opts(r"\(E_I = 0\)", r"\(E_I\) is minimum", r"\(E_I = E_{II}\)", r"\(E_{II}\) is maximum"),
  ["B"], None)

at(9)

q(25, "Current Electricity",
  p("Figure shows three resistor configurations R1, R2 and R3 connected to 3 V battery. If the power dissipated by the configuration R1, R2 and R3 is P1, P2 and P3, respectively, then",
    img(25, 9, (210, 210, 1010, 535), "three resistor networks R1, R2 and R3 of 1 ohm resistors, each connected to a 3 V battery")),
  opts(r"\(P_1 > P_2 > P_3\)", r"\(P_1 > P_3 > P_2\)", r"\(P_2 > P_1 > P_3\)", r"\(P_3 > P_2 > P_1\)"),
  ["C"], None)

q(26, "Dual Nature of Radiation and Matter",
  p("Which one of the following statements is WRONG in the context of X-rays generated from a X-ray tube?"),
  opts("Wavelength of characteristic X-rays decreases when the atomic number of the target increases",
       "Cut-off wavelength of the continuous X-rays depends on the atomic number of the target",
       "Intensity of the characteristic X-rays depends on the electrical power given to the X-ray tube",
       "Cut-off wavelength of the continuous X-rays depends on the energy of the electrons in the X-ray tube"),
  ["B"], None)

q(27, "Ray Optics and Optical Instruments",
  p(r"Two beams of red and violet colours are made to pass separately through a prism (angle of the prism is \(60^\circ\)). In the position of minimum deviation, the angle of refraction will be"),
  opts(r"\(30^\circ\) for both the colours", "greater for the violet colour", "greater for the red colour",
       r"equal but not \(30^\circ\) for both the colours"),
  ["A"], None)

at(10)

q(28, "Kinetic Theory",
  p(r"An ideal gas is expanding such that \(PT^2 = \) constant. The coefficient of volume expansion of the gas is"),
  opts(r"\(\frac{1}{T}\)", r"\(\frac{2}{T}\)", r"\(\frac{3}{T}\)", r"\(\frac{4}{T}\)"),
  ["C"], None)

q(29, "Gravitation",
  p(r"A spherically symmetric gravitational system of particles has a mass density \(\rho = \begin{cases}\rho_0 & \text{for } r \le R\\ 0 & \text{for } r > R\end{cases}\)",
    r"where \(\rho_0\) is a constant. A test mass can undergo circular motion under the influence of the gravitational field of particles. Its speed V as a function of distance r (\(0 \lt r \lt \infty\)) from the centre of the system is represented by"),
  opts(img(29, 10, (245, 545, 540, 780), "graph of V against r: rises linearly from the origin up to r = R, then stays constant"),
       img(29, 10, (650, 545, 940, 780), "graph of V against r: falls steeply from very large values near r = 0 and flattens out for larger r"),
       img(29, 10, (245, 820, 540, 1045), "graph of V against r: rises linearly up to r = R, then falls off as a decreasing curve"),
       img(29, 10, (650, 820, 940, 1045), "graph of V against r: constant up to r = R, then falls off as a decreasing curve")),
  ["C"], None)

q(30, "System of Particles and Rotational Motion",
  p(r"Two balls, having linear momenta \(\vec{p}_1 = p\hat{i}\) and \(\vec{p}_2 = -p\hat{i}\), undergo a collision in free space. There is no external force acting on the balls. Let \(\vec{p}_1'\) and \(\vec{p}_2'\) be their final momenta. The following option(s) is(are) NOT ALLOWED for any non-zero value of \(p, a_1, a_2, b_1, b_2, c_1\) and \(c_2\)."),
  opts(r"\(\vec{p}_1' = a_1\hat{i} + b_1\hat{j} + c_1\hat{k}\)<br>\(\vec{p}_2' = a_2\hat{i} + b_2\hat{j}\)",
       r"\(\vec{p}_1' = c_1\hat{k}\)<br>\(\vec{p}_2' = c_2\hat{k}\)",
       r"\(\vec{p}_1' = a_1\hat{i} + b_1\hat{j} + c_1\hat{k}\)<br>\(\vec{p}_2' = a_2\hat{i} + b_2\hat{j} - c_1\hat{k}\)",
       r"\(\vec{p}_1' = a_1\hat{i} + b_1\hat{j}\)<br>\(\vec{p}_2' = a_2\hat{i} + b_1\hat{j}\)"),
  ["A", "D"], None, multi=True)

at(11)

q(31, "Nuclei",
  p("Assume that the nuclear binding energy per nucleon (B/A) versus mass number (A) is as shown in the figure. Use this plot to choose the correct choice(s) given below.",
    img(31, 11, (420, 145, 890, 455), "step graph of B/A against A: B/A is 2 for A below 100, 8 for A between 100 and 200, and 4 for A above 200")),
  opts(r"Fusion of two nuclei with mass numbers lying in the range of \(1 \lt A \lt 50\) will release energy",
       r"Fusion of two nuclei with mass numbers lying in the range of \(51 \lt A \lt 100\) will release energy",
       r"Fission of a nucleus lying in the mass range of \(100 \lt A \lt 200\) will release energy when broken into two equal fragments",
       r"Fission of a nucleus lying in the mass range of \(200 \lt A \lt 260\) will release energy when broken into two equal fragments"),
  ["B", "D"], None, multi=True)

q(32, "Moving Charges and Magnetism",
  p(r"A particle of mass m and charge q, moving with velocity V enters Region II normal to the boundary as shown in the figure. Region II has a uniform magnetic field B perpendicular to the plane of the paper. The length of the Region II is \(\ell\). Choose the correct choice(s).",
    img(32, 11, (420, 920, 800, 1120), "Regions I, II and III side by side; a particle with velocity V enters Region II, which has a magnetic field into the page and length l, normal to the boundary")),
  opts(r"The particle enters Region III only if its velocity \(V \gt \frac{q\ell B}{m}\)",
       r"The particle enters Region III only if its velocity \(V \lt \frac{q\ell B}{m}\)",
       r"Path length of the particle in Region II is maximum when velocity \(V = \frac{q\ell B}{m}\)",
       "Time spent in Region II is same for any velocity V as long as the particle returns to Region I"),
  ["A", "C", "D"], None, multi=True)

at(12)

q(33, "Wave Optics",
  p(r"In a Young's double slit experiment, the separation between the two slits is d and the wavelength of the light is \(\lambda\). The intensity of light falling on slit 1 is four times the intensity of light falling on slit 2. Choose the correct choice(s)."),
  opts(r"If \(d = \lambda\), the screen will contain only one maximum",
       r"If \(\lambda \lt d \lt 2\lambda\), at least one more maximum (besides the central maximum) will be observed on the screen",
       "If the intensity of light falling on slit 1 is reduced so that it becomes equal to that of slit 2, the intensities of the observed dark and bright fringes will increase",
       "If the intensity of light falling on slit 2 is increased so that it becomes equal to that of slit 1, the intensities of the observed dark and bright fringes will increase"),
  ["A", "B"], None, multi=True)

q(34, "Current Electricity",
  p("<b>STATEMENT-1</b>",
    "In a Meter Bridge experiment, null point for an unknown resistance is measured. Now, the unknown resistance is put inside an enclosure maintained at a higher temperature. The null point can be obtained at the same point as before by decreasing the value of the standard resistance.",
    "<b>and</b>",
    "<b>STATEMENT-2</b>",
    "Resistance of a metal increases with increase in temperature."),
  AR, ["D"], None)

q(35, "Gravitation",
  p("<b>STATEMENT-1</b>",
    "An astronaut in an orbiting space station above the Earth experiences weightlessness.",
    "<b>and</b>",
    "<b>STATEMENT-2</b>",
    "An object moving around the Earth under the influence of Earth's gravitational force is in a state of 'free-fall'."),
  AR, ["A"], None)

at(13)

q(36, "System of Particles and Rotational Motion",
  p("<b>STATEMENT-1</b>",
    "Two cylinders, one hollow (metal) and the other solid (wood) with the same mass and identical dimensions are simultaneously allowed to roll without slipping down an inclined plane from the same height. The hollow cylinder will reach the bottom of the inclined plane first.",
    "<b>and</b>",
    "<b>STATEMENT-2</b>",
    "By the principle of conservation of energy, the total kinetic energies of both the cylinders are identical when they reach the bottom of the incline."),
  AR, ["D"], None)

q(37, "Mechanical Properties of Fluids",
  p("<b>STATEMENT-1</b>",
    "The stream of water flowing at high speed from a garden hose pipe tends to spread like a fountain when held vertically up, but tends to narrow down when held vertically down.",
    "<b>and</b>",
    "<b>STATEMENT-2</b>",
    "In any steady flow of an incompressible fluid, the volume flow rate of the fluid remains constant."),
  AR, ["A"], None)

at(14)

BUB = p(r"A small spherical monoatomic ideal gas bubble \(\left(\gamma = \frac{5}{3}\right)\) is trapped inside a liquid of density \(\rho_\ell\) (see figure). Assume that the bubble does not exchange any heat with the liquid. The bubble contains n moles of gas. The temperature of the gas when the bubble is at the bottom is \(T_0\), the height of the liquid is H and the atmospheric pressure is \(P_0\) (Neglect surface tension).")

def bub(no):
    return BUB + p(img(no, 14, (420, 350, 860, 600), "a container of liquid of height H open to pressure P0, with a small gas bubble at height y above the bottom"))

q(38, "Mechanical Properties of Fluids",
  bub(38) + p("As the bubble moves upwards, besides the buoyancy force the following forces are acting on it"),
  opts("Only the force of gravity",
       "The force due to gravity and the force due to the pressure of the liquid",
       "The force due to gravity, the force due to the pressure of the liquid and the force due to viscosity of the liquid",
       "The force due to gravity and the force due to viscosity of the liquid"),
  ["D"], None)

q(39, "Thermodynamics",
  bub(39) + p("When the gas bubble is at a height y from the bottom, its temperature is"),
  opts(r"\(T_0\left(\frac{P_0 + \rho_\ell g H}{P_0 + \rho_\ell g y}\right)^{2/5}\)",
       r"\(T_0\left(\frac{P_0 + \rho_\ell g (H - y)}{P_0 + \rho_\ell g H}\right)^{2/5}\)",
       r"\(T_0\left(\frac{P_0 + \rho_\ell g H}{P_0 + \rho_\ell g y}\right)^{3/5}\)",
       r"\(T_0\left(\frac{P_0 + \rho_\ell g (H - y)}{P_0 + \rho_\ell g H}\right)^{3/5}\)"),
  ["B"], None)

at(15)

q(40, "Mechanical Properties of Fluids",
  BUB + p(img(40, 14, (420, 350, 860, 600), "a container of liquid of height H open to pressure P0, with a small gas bubble at height y above the bottom"))
  + p("The buoyancy force acting on the gas bubble is (Assume R is the universal gas constant)"),
  opts(r"\(\rho_\ell n R g T_0 \frac{(P_0 + \rho_\ell g H)^{2/5}}{(P_0 + \rho_\ell g y)^{7/5}}\)",
       r"\(\frac{\rho_\ell n R g T_0}{(P_0 + \rho_\ell g H)^{2/5}\,[P_0 + \rho_\ell g (H - y)]^{3/5}}\)",
       r"\(\rho_\ell n R g T_0 \frac{(P_0 + \rho_\ell g H)^{3/5}}{(P_0 + \rho_\ell g y)^{8/5}}\)",
       r"\(\frac{\rho_\ell n R g T_0}{(P_0 + \rho_\ell g H)^{3/5}\,[P_0 + \rho_\ell g (H - y)]^{2/5}}\)"),
  ["B"], None)

HE = r"In a mixture of H &minus; He<sup>+</sup> gas (He<sup>+</sup> is singly ionized He atom), H atoms and He<sup>+</sup> ions are excited to their respective first excited states. Subsequently, H atoms transfer their total excitation energy to He<sup>+</sup> ions (by collisions). Assume that the Bohr model of atom is exactly valid."

q(41, "Atoms",
  p(HE, r"The quantum number n of the state finally populated in He<sup>+</sup> ions is"),
  opts("2", "3", "4", "5"), ["C"], None)

q(42, "Atoms",
  p(HE, r"The wavelength of light emitted in the visible region by He<sup>+</sup> ions after collisions with H atoms is"),
  opts(r"\(6.5 \times 10^{-7}\) m", r"\(5.6 \times 10^{-7}\) m", r"\(4.8 \times 10^{-7}\) m", r"\(4.0 \times 10^{-7}\) m"),
  ["C"], None)

q(43, "Atoms",
  p(HE, r"The ratio of the kinetic energy of the n = 2 electron for the H atom to that of He<sup>+</sup> ion is"),
  opts(r"\(\frac{1}{4}\)", r"\(\frac{1}{2}\)", "1", "2"), ["A"], None)

at(16)

BLK = p(r"A small block of mass M moves on a frictionless surface of an inclined plane, as shown in figure. The angle of the incline suddenly changes from \(60^\circ\) to \(30^\circ\) at point B. The block is initially at rest at A. Assume that collisions between the block and the incline are totally inelastic (\(g = 10\ \text{m/s}^2\)).")

def blk(no):
    return BLK + p(img(no, 16, (420, 255, 890, 610), "block of mass M at A on a 60 degree incline reaching B, then a 30 degree incline down to C; horizontal distances are root 3 m from the vertical to B and 3 root 3 m from B to C"))

q(44, "Work, Energy and Power",
  blk(44) + p("The speed of the block at point B immediately after it strikes the second incline is"),
  opts(r"\(\sqrt{60}\) m/s", r"\(\sqrt{45}\) m/s", r"\(\sqrt{30}\) m/s", r"\(\sqrt{15}\) m/s"), ["B"], None)

q(45, "Work, Energy and Power",
  blk(45) + p("The speed of the block at point C, immediately before it leaves the second incline is"),
  opts(r"\(\sqrt{120}\) m/s", r"\(\sqrt{105}\) m/s", r"\(\sqrt{90}\) m/s", r"\(\sqrt{75}\) m/s"), ["B"], None)

q(46, "Work, Energy and Power",
  blk(46) + p("If collision between the block and the incline is completely elastic, then the vertical (upward) component of the velocity of the block at point B, immediately after it strikes the second incline is"),
  opts(r"\(\sqrt{30}\) m/s", r"\(\sqrt{15}\) m/s", "0", r"\(-\sqrt{15}\) m/s"), ["C"], None)

paper.save()
