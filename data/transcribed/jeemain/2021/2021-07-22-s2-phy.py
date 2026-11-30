"""22 Jul 2021 Shift 2, Physics (Q1-Q20 single choice, Q21-Q30 numerical), from Resonance's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2021-07-22-s2-phy")
q, img, at = paper.q, paper.img, paper.at

at(2)

q(1, "Alternating Current",
  p(r"In a circuit consisting of a capacitance and a generator with alternating emf \(E_g = E_{g_0}\sin\omega t\), \(V_C\) and \(I_C\) are the voltage and current. Correct phasor diagram for such circuit is :",
    img(1, 2, (388, 418, 670, 596), "a circuit of an alternating-emf generator E_g and a capacitor C in series in one loop, with the current I_C circulating and the voltage V_C marked across the capacitor")),
  opts(img(1, 2, (200, 625, 425, 842), "phasor diagram: V_C and I_C drawn along the same direction, at angle omega t above the horizontal axis"),
       img(1, 2, (634, 605, 865, 842), "phasor diagram: V_C at angle omega t above the horizontal axis and I_C in the exactly opposite direction"),
       img(1, 2, (205, 848, 468, 1080), "phasor diagram: V_C at angle omega t above the horizontal axis and I_C at the same angle below it"),
       img(1, 2, (634, 863, 880, 1080), "phasor diagram: V_C at angle omega t above the horizontal axis and I_C ahead of it, a right angle (90 degrees) to V_C on the other side")),
  ["D"],
  p(r"In pure capacitive circuit, current leads voltage by \(\pi/2\) phase."))

q(2, "Electromagnetic Waves",
  p(r"Intensity of sunlight is observed as 0.092 Wm<sup>&minus;2</sup> at a point in free space. What will be the peak value of magnetic field at that point ? (\(\varepsilon_0 = 8.85 \times 10^{-12}\) C<sup>2</sup>N<sup>&minus;1</sup>m<sup>&minus;2</sup>)."),
  opts(r"\(1.96 \times 10^{-8}\) T", "5.88 T", r"\(2.77 \times 10^{-8}\) T", "8.31 T"),
  ["C"],
  p(r"\(\frac{1}{2}\varepsilon_0 E_0^2 \cdot C = I\)",
    r"\(E_0^2 = \frac{2I}{\varepsilon_0 C}\)",
    r"\(E_0 = \sqrt{\frac{2I}{\varepsilon_0 C}}\)",
    r"\(B_0 = \frac{E_0}{C} = \frac{1}{C}\sqrt{\frac{2I}{\varepsilon_0 C}} = 2.77 \times 10^{-8}\) T"))

at(3)

q(3, "Magnetism and Matter",
  p("Choose the correct option :"),
  opts("True dip is always equal to apparent dip.", "True dip is less than the apparent dip.",
       "True dip is always greater than the apparent dip.", "True dip is not mathematically related to apparent dip."),
  ["B"],
  None)

q(4, "Work, Energy and Power",
  p(r"A porter lifts a suitcase of mass 80 kg and at the destination lowers it down by a distance of 80 cm with a constant velocity. Calculate the work done by the porter in lowering the suitcase. (take g = 9.8 ms<sup>&minus;2</sup>)"),
  opts("784.0 J", r"&minus;62700.0 J", "627.2 J", r"&minus;627.2 J"),
  ["D"],
  p(img(4, 3, (170, 745, 800, 967), "an 80 kg block with the force of the person F_person upward and mg downward while it moves down at constant velocity, and the block lowered through 80 cm"),
    r"\(F_{person} = mg = 784\) N",
    r"\(W_{person} = F_p s\cos 180^\circ = -784 \times 80 \times 10^{-2} = -627.2\) J"))

q(5, "Oscillations",
  p(r"\(T_0\) is the time period of a simple pendulum at a place. If the length of the pendulum is reduced to \(\frac{1}{16}\) times of its initial value, the modified time period is :"),
  opts(r"\(T_0\)", r"\(\frac{1}{4}T_0\)", r"\(8\pi T_0\)", r"\(4T_0\)"),
  ["B"],
  p(r"\(T = 2\pi\sqrt{\frac{\ell}{g}}\)",
    r"\(T' = 2\pi\sqrt{\frac{\ell}{16g}} = \frac{T}{4}\)"))

at(4)

q(6, "System of Particles and Rotational Motion",
  p(r"Consider a situation in which a ring, a solid cylinder and a solid sphere roll down on the same inclined plane without slipping, Assume that they start rolling from rest and having identical diameter. The correct statement for this situation is :"),
  opts("The sphere has the greatest and the ring has least velocity of the centre of mass at the bottom of the inclined plane.",
       "The ring has the greatest and the cylinder has the least velocity of the centre of mass at the bottom of the inclined plane.",
       "All of them will have same velocity",
       "The cylinder has the greatest and the sphere has the least velocity of the centre of mass at the bottom of the inclined plane."),
  ["A"],
  p(r"\(mgh = \frac{1}{2}I_{cm}\omega^2 + \frac{1}{2}mv^2\)",
    r"\(V = \sqrt{\frac{2gh}{1 + \frac{I_{cm}}{mR^2}}}\)",
    r"As \(I\uparrow,\ V\downarrow\)"))

q(7, "Kinetic Theory",
  p(r"What will be the average value of energy for a monoatomic gas in thermal equilibrium at temperature T?"),
  opts(r"\(\frac{1}{2}k_BT\)", r"\(\frac{3}{2}k_BT\)", r"\(\frac{2}{3}k_BT\)", r"\(k_BT\)"),
  ["B"],
  p(r"A monoatomic gas molecule has 3 (translational) degrees of freedom, each with average energy \(\frac{1}{2}k_BT\), so its average energy is \(\frac{3}{2}k_BT\)."),
  key="Verified on review (printed key: option 2)",
  note="The source dropped the quantity being averaged (\"average value for a monoatomic gas\"); \"of energy\" was restored. Naming the gas as monoatomic only matters for the energy per molecule, which is 3 x (1/2)k_B T = (3/2)k_B T, option 2, the printed key. A one-line solution was added.")

q(8, "Alternating Current",
  p("Match List-I with List-II :",
    r"List-I: (a) \(\omega L > \frac{1}{\omega C}\); (b) \(\omega L = \frac{1}{\omega C}\); (c) \(\omega L < \frac{1}{\omega C}\); (d) Resonant frequency",
    "List-II: (i) Current is in phase with emf; (ii) Current lags behind the applied emf; (iii) Maximum current occurs; (iv) Current leads the emf",
    "Choose the correct answer from the option given below:"),
  opts("(a)-(iv); (b)-(iii); (c)-(ii); (d)-(i)", "(a)-(ii); (b)-(i); (c)-(iv); (d)-(iii)",
       "(a)-(ii); (b)-(i); (c)-(iii); (d)-(iv)", "(a)-(iii); (b)-(i); (c)-(iv); (d)-(ii)"),
  ["B"],
  None)

at(5)

q(9, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p(r"Consider a situation in which reverse biased current of a particular P-N junction increases when it is exposed to a light of wavelength \(\le\) 621 nm. During this process, enhancement in carrier concentration takes place due to generation of hole-electron pairs. The value of band gap is nearly."),
  opts("4 eV", "1 eV", "2 eV", "0.5 eV"),
  ["C"],
  p(r"\(E = \frac{hc}{\lambda} = eV\)",
    r"\(V = \frac{hc}{\lambda e}\)",
    r"\(= \frac{1224\ \text{eV}-\text{nm}}{e \times 612\ \text{nm}} = 2\) volt",
    "Band gap = 2 eV"),
  note="The solution uses 612 nm and 1224 eV-nm where the question has 621 nm; it does not change the answer.")

q(10, "Current Electricity",
  p(r"A copper (Cu) rod of length 25 cm and cross-sectional area 3 mm<sup>2</sup> is joined with a similar Aluminium (Al) rod as shown in figure. Find the resistance of the combination between the ends A and B. (Take Resistivity of Copper = \(1.7 \times 10^{-8}\ \Omega\)m, Resistivity of Aluminium = \(2.6 \times 10^{-8}\ \Omega\)m)",
    img(10, 5, (388, 703, 670, 788), "a copper rod (Cu) and an aluminium rod (Al) drawn one above the other, both joined to the terminal A on the left and to the terminal B on the right, so that they are in parallel")),
  opts(r"0.858 m\(\Omega\)", r"0.0858 m\(\Omega\)", r"2.170 m\(\Omega\)", r"1.420 m\(\Omega\)"),
  ["A"],
  p(r"\(R_{eq} = \frac{R_1R_2}{R_1 + R_2} = \frac{\rho_1\frac{\ell}{A}\,\rho_2\left(\frac{\ell}{A}\right)}{\rho_1\left(\frac{\ell}{A}\right) + \rho_2\left(\frac{\ell}{A}\right)}\)",
    r"\(= \frac{\ell}{A}\left(\frac{\rho_1\rho_2}{\rho_1 + \rho_2}\right) = \frac{0.25}{3\times 10^{-6}}\left(\frac{1.7\times 10^{-8}\times 2.6\times 10^{-8}}{1.7\times 10^{-8} + 2.6\times 10^{-8}}\right)\)",
    r"\(= 0.085 \times 10^{-2} = 0.858\) m\(\Omega\)"),
  key="Verified on review (printed key: option 1)",
  note="The source gives only copper's resistivity; aluminium's, 2.6 x 10^-8 ohm m (the value the working uses), was added to the question. Then R = (l/A) rho1 rho2/(rho1 + rho2) = 0.857 milliohm, option 1; any realistic value for aluminium (2.6 to 2.8 x 10^-8) gives about 0.86 to 0.88 milliohm, so no other option is possible.")

at(6)

q(11, "Oscillations",
  p(r"The motion of a mass on a spring, with spring constant K is as shown in figure.",
    img(11, 6, (470, 148, 725, 272), "a spring fixed to a wall on the left and attached to a block, with a dashed block to the right showing the displacement x"),
    r"The equation of motion is given by \(x(t) = A\sin\omega t + B\cos\omega t\), \(\omega = \sqrt{\frac{K}{m}}\)",
    r"Suppose that at time t = 0, the position of mass is x(0) and velocity \(\upsilon(0)\), then its displacement can also be represented as \(x(t) = C\cos(\omega t - \phi)\), where C and \(\phi\) are :"),
  opts(r"\(C = \sqrt{\frac{\upsilon(0)^2}{\omega^2} + x(0)^2},\ \phi = \tan^{-1}\left(\frac{\upsilon(0)}{x(0)\omega}\right)\)",
       r"\(C = \sqrt{\frac{2\upsilon(0)^2}{\omega^2} + x(0)^2},\ \phi = \tan^{-1}\left(\frac{x(0)\omega}{2\upsilon(0)}\right)\)",
       r"\(C = \sqrt{\frac{2\upsilon(0)^2}{\omega^2} + x(0)^2},\ \phi = \tan^{-1}\left(\frac{\upsilon(0)}{x(0)\omega}\right)\)",
       r"\(C = \sqrt{\frac{\upsilon(0)^2}{\omega^2} + x(0)^2},\ \phi = \tan^{-1}\left(\frac{x(0)\omega}{\upsilon(0)}\right)\)"),
  ["A"],
  p(r"\(x(t) = A\sin\omega t + B\cos\omega t\), \(v(t) = A\omega\cos\omega t - B\omega\sin\omega t\)",
    r"\(x(0) = B,\ v(0) = A\omega\)",
    r"A right-angled triangle with perpendicular sides A and B, hypotenuse \(\sqrt{A^2 + B^2}\) and angle \(\phi\) between B and the hypotenuse.",
    r"\(\sqrt{A^2 + B^2}\cos(\omega t - \phi)\)",
    r"\(C = \sqrt{A^2 + B^2} \Rightarrow C = \sqrt{\frac{\upsilon(0)^2}{\omega^2} + x(0)^2}\)",
    r"\(\phi = \tan^{-1}\left(\frac{A}{B}\right) \Rightarrow \phi = \tan^{-1}\left(\frac{\upsilon(0)}{x(0)\omega}\right)\)"),
  note="In the printed solution figure the hypotenuse is labelled with A^2 + B instead of A^2 + B^2; written correctly here.")

q(12, "Electric Charges and Fields",
  p(r"An electric dipole is placed on x-axis in proximity to a line charge of linear charge density \(3.0\times 10^{-6}\) C/m. Line charge is placed on z-axis and positive and negative charge of dipole is at a distance of 10 mm and 12 mm from the origin respectively. If total force of 4 N is exerted on the dipole, find out the amount of positive or negative charge of the dipole."),
  opts("0.485 mC", r"4.44 \(\mu\)C", "815.1 nC", r"8.8 \(\mu\)C"),
  ["B"],
  p(img(12, 7, (180, 118, 500, 325), "a vertical line charge lambda through the origin, with the positive charge of the dipole at 10 mm and the negative charge at 12 mm along the x-axis"),
    "Let charge be Q",
    r"Net force \(= \frac{2k\lambda Q}{r_1} + \frac{2k\lambda(-Q)}{r_2}\)",
    r"\(4\text{ N} = 2k\lambda Q\left[\frac{1}{r_1} - \frac{1}{r_2}\right]\)",
    r"\(4\text{ N} = 2\times 9\times 10^{9}\times 3\times 10^{-6}\,Q\left[\frac{1}{10} - \frac{1}{12}\right]\times 10^{3}\)",
    r"\(4\text{ N} = 54\times 10^{6}\,Q\times\frac{1}{60}\)",
    r"\(Q = 4.44\times 10^{-6}\) C \(= 4.44\ \mu\)C"))

at(7)

q(13, "Motion in a Plane",
  p(r"What will be the projection of vector \(\vec{A} = \hat{i} + \hat{j} + \hat{k}\) on vector \(\vec{B} = \hat{i} + \hat{j}\) ?"),
  opts(r"\(2(\hat{i} + \hat{j} + \hat{k})\)", r"\(\sqrt{2}(\hat{i} + \hat{j})\)", r"\((\hat{i} + \hat{j})\)", r"\(\sqrt{2}(\hat{i} + \hat{j} + \hat{k})\)"),
  ["C"],
  p(r"\(|\vec{A}|\cos\theta\,\hat{B}\)",
    r"\(\frac{\vec{A}\cdot\vec{B}}{|\vec{B}|}\hat{B} = \hat{i} + \hat{j}\)"))

q(14, "Laws of Motion",
  p(r"A bullet of '4 g' mass is fired from a gun of mass 4 kg. If the bullet moves the muzzle speed of 50 ms<sup>&minus;1</sup>, the impulse imparted to the gun and velocity of recoil of gun are :"),
  opts(r"0.4 kg ms<sup>&minus;1</sup>, 0.1 ms<sup>&minus;1</sup>", r"0.2 kg ms<sup>&minus;1</sup>, 0.1 ms<sup>&minus;1</sup>",
       r"0.2 kg ms<sup>&minus;1</sup>, 0.05 ms<sup>&minus;1</sup>", r"0.4 kg ms<sup>&minus;1</sup>, 0.05 ms<sup>&minus;1</sup>"),
  ["C"],
  p("Initial momentum = final momentum",
    r"\(0 = m_GV_G + m_BV_b\)",
    r"\(\Rightarrow 0 = 4\times V_G + \frac{4}{1000}V_b\)",
    r"\(\Rightarrow V_b = -1000\,V_G\) ....(1)",
    r"\(V_{bG} = V_b - V_G\)",
    r"\(\Rightarrow 50 = V_b - V_G\) ....(2)",
    r"\(\Rightarrow 50 = -1001\,V_G\)",
    r"\(V_G \approx 0.05\) m/s",
    r"impulse \(= m_GV_G = 4\times 0.05 = 0.2\) kg m/s"))

at(8)

q(15, "Magnetism and Matter",
  p(r"<b>Statement-I:</b> The ferromagnetic property depends on temperature. At high temperature, ferromagnet becomes paramagnet.",
    r"<b>Statement-II:</b> At high temperature, the domain wall area of a ferromagnetic substance increases.",
    "In the light of the above statements, choose the most appropriate answer from the option given below:"),
  opts("Both Statement-I and Statement-II are true", "Statement-I is false but Statement-II is true",
       "Both Statement-I and Statement-II are false", "Statement-I is true but Statement-II is false"),
  ["D"],
  None)

q(16, "Nuclei",
  p(r"A nucleus with mass number 184 initially at rest emits an \(\alpha\)-particle. If the Q value of the reaction is 5.5 MeV, calculate the kinetic energy of the \(\alpha\)-particle."),
  opts("5.5 MeV", "5.0 MeV", "5.38 MeV", "0.12 MeV"),
  ["C"],
  p(r"The parent nucleus A (184 amu) at rest splits into the daughter nucleus X (180 amu) and the \(\alpha\) particle (4 amu), which move with equal and opposite momentum P.",
    r"\(k_\alpha = \left(\frac{A - 4}{A}\right)Q = 5.38\) MeV"))

at(9)

q(17, "Electromagnetic Waves",
  p(r"What should be the height of transmitting antenna and the population covered if the television telecast is to cover a radius of 150 km? The average population density around the tower is 2000/ km<sup>2</sup> and the value of \(R_e = 6.5\times 10^{6}\) m."),
  opts(r"Height = 1731 m, Population Covered = \(1413\times 10^{5}\)", r"Height = 1600 m, Population Covered = \(2\times 10^{5}\)",
       r"Height = 1800 m, Population Covered = \(1413\times 10^{8}\)", r"Height = 1241 m, Population Covered = \(7\times 10^{5}\)"),
  ["A"],
  p("Radius of earth = 6400 km",
    "d = 150 km",
    "height of Antena = ?",
    r"\(d = \sqrt{2Rh}\)",
    r"\(h = \frac{d^2}{2R} = \frac{150\times 150\times 10^{6}}{2\times 6.5\times 10^{6}} = 1730.7 \approx 1731\) m",
    r"Population covered \(\Rightarrow 2\pi Rh\times\) density",
    r"\(2\pi\times 6.5\times 10^{6}\times 1730.7\times 2000\times 10^{-6} \approx 1413\times 10^{5}\)"),
  note="The solution first quotes the radius of earth as 6400 km but then uses 6.5 x 10^6 m, as given in the question; it does not change the answer.")

q(18, "Dual Nature of Radiation and Matter",
  p(r"An electron of mass \(m_e\) and a proton of mass \(m_p\) are accelerated through the same potential difference. The ratio of the de-Broglie wavelength associated with the electron to that with the proton is:"),
  opts(r"\(\frac{m_p}{m_e}\)", "1", r"\(\frac{m_e}{m_p}\)", r"\(\sqrt{\frac{m_p}{m_e}}\)"),
  ["D"],
  p(r"\(\lambda = \frac{h}{p} = \frac{h}{\sqrt{2mqV}}\)",
    r"\(\frac{\lambda_e}{\lambda_p} = \sqrt{\frac{m_p}{m_e}}\)"))

q(19, "Gravitation",
  p(r"A body is projected vertically upwards from the surface of earth with a velocity sufficient enough to carry to infinity. The time taken by it to reach height h is ______ s."),
  opts(r"\(\sqrt{\frac{2R_e}{g}}\left[\left(1 + \frac{h}{R_e}\right)^{\frac{3}{2}} - 1\right]\)",
       r"\(\sqrt{\frac{R_e}{2g}}\left[\left(1 + \frac{h}{R_e}\right)^{\frac{3}{2}} - 1\right]\)",
       r"\(\frac{1}{3}\sqrt{\frac{R_e}{2g}}\left[\left(1 + \frac{h}{R_e}\right)^{\frac{3}{2}} - 1\right]\)",
       r"\(\frac{1}{3}\sqrt{\frac{2R_e}{g}}\left[\left(1 + \frac{h}{R_e}\right)^{\frac{3}{2}} - 1\right]\)"),
  ["D"],
  p(r"\(\frac{1}{2}mv^2 - \frac{GMm}{R + y} = 0\)",
    r"\(\Rightarrow v = \sqrt{\frac{2GM}{R + y}}\)",
    r"\(\Rightarrow \frac{dy}{dt} = \sqrt{\frac{2Gm}{R + y}}\)",
    r"\(\Rightarrow \int_0^y \sqrt{R + y}\,dy = \sqrt{2Gm}\int_0^t dt\ \Rightarrow \left[\frac{2(R + y)^{\frac{3}{2}}}{3}\right]_0^y = \sqrt{2Gm}\,t\)",
    r"\(\Rightarrow \frac{2}{3}\left[(R + y)^{\frac{3}{2}} - R^{\frac{3}{2}}\right] = \sqrt{2Gm}\,t \Rightarrow t = \frac{\frac{2}{3}\left[(R + y)^{\frac{3}{2}} - R^{\frac{3}{2}}\right]}{\sqrt{2Gm}}\)",
    r"\(\Rightarrow \frac{1}{3}\sqrt{\frac{2R_e}{g}}\left[\left(1 + \frac{h}{R_e}\right)^{\frac{3}{2}} - 1\right]\)"))

at(10)

q(20, "Ray Optics and Optical Instruments",
  p(r"A ray of light passes from a denser medium to a rarer medium at an angle of incidence i. The reflected and refracted rays make an angle of 90&deg; with each other. The angle of reflection and refraction are respectively r and r'. The critical angle is given by:",
    img(20, 10, (460, 878, 684, 1070), "a ray in a denser medium (hatched, above) striking the boundary at angle of incidence i, the reflected ray at angle r and the refracted ray in the rarer medium below at angle r' from the vertical normal")),
  opts(r"\(\sin^{-1}(\tan r)\)", r"\(\sin^{-1}(\cot r)\)", r"\(\tan^{-1}(\sin i)\)", r"\(\sin^{-1}(\tan r')\)"),
  ["A"],
  p(r"\(i = r\) &amp; \(r' = 90 - r\)",
    r"\(\theta_C = \sin^{-1}\left(\frac{1}{\mu}\right)\)",
    r"\(= \sin^{-1}\left(\frac{\sin i}{\sin r'}\right) = \sin^{-1}\left(\frac{\sin i}{\sin r}\right) = \sin^{-1}(\tan r)\)"),
  note="The last step of the printed working has sin r in the denominator where it should be cos r (sin r' = cos r); the answer is unaffected.")

at(11)

NUMNOTE = "The paper numbers the numerical section 1 to 10 again, which clashes with the single-choice numbers, so it is numbered 21 to 30 here (printed number {n})."

q(21, "Mechanical Properties of Solids",
  p(r"The area of cross-section of a railway track is 0.01 m<sup>2</sup>. The temperature variation is 10&deg;C. Coefficient of linear expansion of material of track 10<sup>&minus;5</sup>/&deg;C. The energy stored per meter in the track is ______ J/m. (Young's modulus of material of track is \(10^{11}\) Nm<sup>&minus;2</sup>)"),
  [],
  {"value": 5, "tolerance": 0},
  p(r"\(U = \frac{1}{2}\times\text{stress}\times\text{strain}\times\text{volume}\)",
    r"\(U = \frac{1}{2}\times\text{stress}\times\text{strain}\times A\ell\)",
    r"\(\frac{U}{\ell} = \frac{1}{2}\times\text{stress}\times\text{strain}\times A\)",
    r"\(= \frac{1}{2}\times Y\times(\text{strain})^2\times A\)",
    r"\(= \frac{1}{2}\times Y\left(\frac{\Delta\ell}{\ell}\right)^2\times A = \frac{1}{2}Y\left(\frac{\ell\alpha\Delta t}{\ell}\right)^2\times A = \frac{1}{2}Y\alpha^2\Delta t^2 A\)",
    r"\(= \frac{1}{2}\times 10^{11}\times 10^{-10}\times 10\times 10\times 10^{-2} = 5\) Joule/m"),
  note=NUMNOTE.format(n=1))

q(22, "Thermal Properties of Matter",
  p(r"In 5 minutes, a body cools from 75&deg;C to 65&deg;C at room temperature of 25&deg;C. The temperature of body at the end of next 5 minutes is ______ &deg;C."),
  [],
  {"value": 57, "tolerance": 0},
  p(r"\(\frac{\Delta T}{t} = K\left(\frac{T_1 + T_2}{2} - T_0\right)\)",
    r"\(\frac{75 - 65}{5} = K\left(\frac{75 + 65}{2} - 25\right)\) ...(1)",
    r"\(\frac{65 - T}{5} = K\left(\frac{T + 65}{2} - 25\right)\) ...(2)",
    "Eq(2)/Eq(1)",
    r"\(\frac{65 - T}{75 - 65} = \frac{\frac{T + 65}{2} - 25}{\frac{75 + 65}{2} - 25}\)",
    r"\(\frac{65 - T}{10} = \frac{T + 15}{90}\)",
    r"\(90\times 65 - 90T = 10T + 10\times 15\)",
    r"\(100T = 90\times 65 - 15\times 10\)",
    r"\(T = 57^\circ\)C"),
  note=NUMNOTE.format(n=2))

at(12)

q(23, "System of Particles and Rotational Motion",
  p(r"The centre of a wheel rolling on a plane surface moves with a speed \(\upsilon_0\). A particle on the rim of the wheel at the same level as the centre will be moving at speed \(\sqrt{x}\,\upsilon_0\). Then the value of x is ______."),
  [],
  {"value": 2, "tolerance": 0},
  p(img(23, 12, (190, 315, 480, 520), "a wheel rolling on the ground with centre speed V_0 = omega_0 R to the right; the particle P on the rim at the level of the centre has velocity omega_0 R upward from the rotation and V_0 to the right, giving V_net"),
    r"\((V_p)_{net} = \sqrt{V_0^2 + (\omega_0R)^2} = \sqrt{V_0^2 + V_0^2} = \sqrt{2}V_0\)"),
  note=NUMNOTE.format(n=3))

q(24, "System of Particles and Rotational Motion",
  p(r"The position of the centre of mass of a uniform semi-circular wire of radius 'R' placed in x-y plane with its centre at the origin and the line joining its ends as x-axis is given by \(\left(0, \frac{xR}{\pi}\right)\). Then, the value of \(|x|\) is ______."),
  [],
  {"value": 2, "tolerance": 0},
  p(img(24, 12, (170, 785, 500, 985), "a semicircular wire above the x-axis with centre at the origin; an element of arc R d-theta at angle theta from the x-axis has height y = R sin theta, and y_cm is marked on the y-axis"),
    r"To find \(y_{cm}\) we use \(y_{cm} = \frac{1}{M}\int dm\,y\) .....(i)",
    r"Here for dm we consider an elemental arc of the ring at an angle \(\theta\) from the x-direction of angular width \(d\theta\). If radius of the ring is R then its y coordinate will be \(R\sin\theta\), here dm is given as",
    r"\(dm = \frac{M}{\pi R}\times R\,d\theta\)",
    r"So from equation ....(i), we have",
    r"\(y_{cm} = \frac{1}{M}\int_0^{\pi}\frac{M}{\pi R}R\,d\theta\,(R\sin\theta) = \frac{R}{\pi}\int_0^{\pi}\sin\theta\,d\theta\)",
    r"\(y_{cm} = \frac{2R}{\pi}\) .....(ii)",
    r"\(\therefore\ x = 2\)"),
  note=NUMNOTE.format(n=4))

at(13)

q(25, "Motion in a Plane",
  p(r"Three particles P, Q and R moving along the vectors \(\vec{A} = \hat{i} + \hat{j}\), \(\vec{B} = \hat{j} + \hat{k}\) and \(\vec{C} = -\hat{i} + \hat{j}\) respectively. They strike on a point and start to move in different directions. Now particle P is moving normal to the plane which contains vector \(\vec{A}\) and \(\vec{B}\). Similarly particle Q is moving normal to the plane which contains vector \(\vec{A}\) and \(\vec{C}\). The angle between the direction of motion of P and Q is \(\cos^{-1}\left(\frac{1}{\sqrt{x}}\right)\). Then the value of x is ______."),
  [],
  {"value": 3, "tolerance": 0},
  p(r"\(\vec{P} = K(\vec{A}\times\vec{B})\)",
    r"\(\begin{vmatrix}\hat{i} &amp; \hat{j} &amp; \hat{k}\\ 1 &amp; 1 &amp; 0\\ 0 &amp; 1 &amp; 1\end{vmatrix} = K(\hat{i} - \hat{j} + \hat{k})\)",
    r"\(\vec{Q} = l(\vec{A}\times\vec{C})\)",
    r"\(\begin{vmatrix}\hat{i} &amp; \hat{j} &amp; \hat{k}\\ 1 &amp; 1 &amp; 0\\ -1 &amp; 1 &amp; 0\end{vmatrix} = 2(\hat{k})l\)",
    r"\(\cos\theta = \frac{\vec{P}\cdot\vec{Q}}{|\vec{P}||\vec{Q}|} = \frac{1}{\sqrt{3}}\)",
    r"\(\theta = \cos^{-1}\left(\frac{1}{\sqrt{3}}\right)\)"),
  note=NUMNOTE.format(n=5))

q(26, "Electric Charges and Fields",
  p(r"The total charge enclosed in an incremental volume of \(2\times 10^{-9}\) m<sup>3</sup> located at the origin is ______ nC, if electric flux density of its field is found as \(D = e^{-x}\sin y\,\hat{i} - e^{-x}\cos y\,\hat{j} + 2z\,\hat{k}\) C/m<sup>2</sup>."),
  [],
  {"value": 4, "tolerance": 0},
  p(r"\(\vec{\nabla}\cdot\vec{D} = \rho\)",
    r"\(\frac{\partial D_x}{\partial x} + \frac{\partial D_y}{\partial y} + \frac{\partial D_z}{\partial z} = -e^{-x}\sin y + e^{-x}\sin y + 2 = \rho\)",
    r"\(\rho = 2\) C/m<sup>3</sup> \(\Rightarrow Q = \rho\,\Delta V = 2 \times 2\times 10^{-9} = 4\times 10^{-9}\) C \(= 4\) nC"),
  key="Verified on review (Resonance: 4 &epsilon;<sub>0</sub>)",
  note="Resonance's working took the divergence of E instead of the given flux density D and printed '4 epsilon0'. Since div D = rho = 2 C/m^3, Q = 2 x 2 x 10^-9 C = 4 nC; the working was corrected to use D.")

at(14)

q(27, "Current Electricity",
  p(r"In and electric circuit, a cell of certain emf provides a potential difference of 1.25 V across a load resistance of 5 \(\Omega\). However, it provides a potential difference of 1V across a load resistance of 2 \(\Omega\). The emf of the cell is given by \(\frac{x}{10}\) V. Then the value of x is ______."),
  [],
  {"value": 15, "tolerance": 0},
  p(img(27, 14, (170, 290, 850, 530), "two circuits, each a cell of emf epsilon with internal resistance r in series with a load: (1) a 5 ohm load between A and B, (2) a 2 ohm load between A' and B'; the current i flows through the load"),
    r"(1) \(I = \frac{1.25}{5} = 0.25\) A",
    r"\(V_{AB} = 5V = \varepsilon - ir\)",
    r"\(1.25 = \varepsilon - 0.25\,r\) ...(1)",
    r"(2) \(I = \frac{1}{2} = 0.5\) A",
    r"\(V_{A'B'} = 1 = \varepsilon - 0.5r\) ...(2)",
    r"Solving (1) &amp; (2)",
    r"\(\varepsilon = 15\) v"),
  note=NUMNOTE.format(n=7) + " The working ends with 'e = 15 v', but solving (1) and (2) gives 1.5 V (so x = 15); the answer is unaffected.")

q(28, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p(r"In a given circuit diagram, a 5 V zener diode along with a series resistance is connected across a 50 V power supply. The minimum value of the resistance required, if the maximum zener current is 90 mA will be ______ \(\Omega\).",
    img(28, 14, (388, 993, 715, 1160), "a 50 V supply V_i feeding a series resistance R, then a zener diode Z in parallel with a load R_L, with the zener voltage V_z across them")),
  [],
  {"value": 500, "tolerance": 0},
  p(r"\(\frac{45}{R} \ge 90\) mA",
    r"\(R \le \frac{45}{90}\times 10^{3}\)",
    r"\(R \le 500\ \Omega\)"),
  note=NUMNOTE.format(n=8) + " The working has the inequality reversed (for the minimum resistance it should read R ≥ 500 ohm); the answer 500 is unaffected.")

at(15)

q(29, "Experimental Skills",
  p(r"Three students \(S_1\), \(S_2\) and \(S_3\) perform an experiment for determining the acceleration due to gravity (g) using a simple pendulum. They use different lengths of pendulum and record time for different number of oscillations. The observations are shown in the table.",
    '<table><tr><th>Student No.</th><th>Length of Pendulum (cm)</th><th>No. of oscillations (n)</th><th>Total time for n oscillations</th><th>Time period (s)</th></tr>'
    '<tr><td>1</td><td>64.0</td><td>8</td><td>128.0</td><td>16.0</td></tr>'
    '<tr><td>2</td><td>64.0</td><td>4</td><td>64.0</td><td>16.0</td></tr>'
    '<tr><td>3</td><td>20.0</td><td>4</td><td>36.0</td><td>9.0</td></tr></table>',
    "(Least count of length = 0.1 cm",
    "least count for time = 0.1 s)",
    r"If \(E_1\), \(E_2\) and \(E_3\) are the percentage errors in 'g' for students 1, 2 and 3 respectively, then the minimum percentage error is obtained by student no. ______."),
  [],
  {"value": 1, "tolerance": 0},
  p(r"Percentage error in 'g' \(= \left(\frac{\Delta\ell}{\ell} + \frac{2\Delta T}{T}\right)\times 100\)"),
  note=NUMNOTE.format(n=9))

q(30, "Ray Optics and Optical Instruments",
  p(r"A ray of light passing through a prism (\(\mu = \sqrt{3}\)) suffers minimum deviation. It is found that the angle of incidence is double the angle of refraction within the prism. Then, the angle of prism is ______ (in degree)."),
  [],
  {"value": 60, "tolerance": 0},
  p(img(30, 15, (170, 805, 560, 1060), "a prism of refractive index root 3 with apex angle A; a ray enters at angle of incidence i, travels inside at angle i/2 to the normal at both faces, and leaves at angle i"),
    r"\(A = \frac{i}{2} + \frac{i}{2} = i\)",
    r"\(1\sin i = \mu\sin\frac{i}{2}\)",
    r"\(2\sin\frac{i}{2}\cos\frac{i}{2} = \sqrt{3}\sin\frac{i}{2}\)",
    r"\(\cos\frac{i}{2} = \frac{\sqrt{3}}{2}\)",
    r"\(\frac{i}{2} = 30^\circ\)",
    r"\(i = 60^\circ\)",
    r"\(\therefore\ A = i = 60^\circ\)"),
  note=NUMNOTE.format(n=10))

paper.save()
