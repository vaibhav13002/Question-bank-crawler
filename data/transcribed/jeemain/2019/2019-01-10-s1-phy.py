"""10 Jan 2019 Shift 1, Physics (Q1-Q30), from Career Point's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2019-01-10-s1-phy")
q, img, at = paper.q, paper.img, paper.at

at(1)

q(1, "Motion in a Plane",
  p("Two guns A and B can fire bullets at speeds 1 km/s and 2 km/s respectively. From a point on a horizontal ground, they are fired in all possible directions. The ratio of maximum areas covered by the bullets fired by the two guns, on the ground is -"),
  opts("1 : 16", "1 : 8", "1 : 2", "1 : 4"),
  ["A"],
  p(img(1, 1, (178, 600, 570, 730), "a projectile path launched at angle theta from a point on the ground, landing at range R; a dashed ellipse around the ground line shows the region reachable by firing in all directions"),
    r"Area covered \(= \pi R^2\)",
    "When R is maximum area covered is also maximum",
    r"\(R = \frac{u^2 \sin 2\theta}{g}\)",
    r"\(R_{max} = \frac{u^2}{g}\ (\theta = 45^\circ)\)",
    r"Area covered \(\propto u^4\)",
    r"Ratio \(= \left(\frac{1}{2}\right)^4 = \frac{1}{16}\)"))

q(2, "Thermal Properties of Matter",
  p(r"A heat source at \(T = 10^3\) K is connected to another heat reservoir at \(T = 10^2\) K by a copper slab which is 1 m thick. Given that the thermal conductivity of copper is \(0.1\ \text{WK}^{-1}\text{m}^{-1}\), the energy flux through it in the steady state is -"),
  opts(r"\(200\ \text{Wm}^{-2}\)", r"\(65\ \text{Wm}^{-2}\)", r"\(120\ \text{Wm}^{-2}\)", r"\(90\ \text{Wm}^{-2}\)"),
  ["D"],
  p(r"Heat current \(H = \frac{kA\Delta T}{L}\)",
    r"Heat flux \(= \frac{H}{A} = \frac{k\Delta T}{L} = \frac{0.1(900)}{1} = 90\ \text{Wm}^{-2}\)"))

at(2)

q(3, "Gravitation",
  p(r"A satellite is moving with a constant speed v in circular orbit around the earth. An object of mass 'm' is ejected from the satellite such that it just escapes from the gravitational pull of the earth. At the time of ejection, the kinetic energy of the object is -"),
  opts(r"\(mv^2\)", r"\(\frac{1}{2}mv^2\)", r"\(\frac{3}{2}mv^2\)", r"\(2mv^2\)"),
  ["A"],
  p(img(3, 2, (470, 330, 760, 545), "a satellite moving with speed v along a circular orbit of radius r around the earth of radius R"),
    r"KE of revolving particle \(= \frac{1}{2}mv^2\)",
    r"Potential energy \(= -2\text{KE} = -mv^2\)",
    "for escape out, total mechanical energy of particle should become zero.",
    r"\(\text{KE} + \text{PE} = 0\)",
    r"\(\text{KE} - mv^2 = 0\)",
    r"\(\text{KE} = mv^2\)"))

q(4, "Electromagnetic Waves",
  p(r"A TV transmission tower has a height of 140 m and the height of the receiving antenna is 40 m. What is the maximum distance upto which signals can be broadcasted from this tower is LOS (Line of Sight) mode ? (Given : radius of earth = \(6.4 \times 10^6\) m)."),
  opts("40 km", "65 km", "48 km", "80 km"),
  ["B"],
  p(r"\(d = \sqrt{2Rh_T} + \sqrt{2Rh_R} = \sqrt{2R}\left(\sqrt{h_T} + \sqrt{h_R}\right)\)",
    r"\(d = \sqrt{2 \times 6400 \times 10^3}\left(\sqrt{140} + \sqrt{40}\right) = 65\ \text{km}\)"))

q(5, "Waves",
  p(r"A train moves towards a stationary observer with speed 34 m/s. The train sounds a whistle and its frequency registered by the observer is \(f_1\). If the speed of the train is reduced to 17 m/s, the frequency registered is \(f_2\). If speed of sound is 340 m/s, then the ratio \(f_1/f_2\) is -"),
  opts("19/18", "20/19", "21/20", "18/17"),
  ["A"],
  p(r"\(f_2 = f_0\left(\frac{v}{v - 17}\right)\)",
    r"\(f_1 = f_0\left(\frac{v}{v - 34}\right)\)",
    r"\(\frac{f_2}{f_1} = \frac{v - 34}{v - 17}\)",
    r"\(= \frac{340 - 34}{340 - 17} = \frac{306}{323} = \frac{18}{19}\)",
    r"\(\frac{f_1}{f_2} = \frac{19}{18}\)"))

at(3)

q(6, "Motion in a Plane",
  p(r"In the cube of side 'a' shown in the figure, the vector from the central point of the face ABOD to the central point of the face BEFO will be -",
    img(6, 3, (470, 505, 780, 782), "a cube of side a with axes x, y, z at vertex O; vertices A, B, E, F, D labelled; G is the centre of face ABOD, H the centre of face BEFO, and a vector is drawn from G to H")),
  opts(r"\(\frac{1}{2}a(\hat{k} - \hat{i})\)", r"\(\frac{1}{2}a(\hat{j} - \hat{i})\)",
       r"\(\frac{1}{2}a(\hat{j} - \hat{k})\)", r"\(\frac{1}{2}a(\hat{i} - \hat{k})\)"),
  ["B"],
  p(img(6, 3, (180, 895, 490, 1145), "the cube with axes x, y, z; the centre of the face in the xz-plane and the centre of the face in the yz-plane are marked with dots"),
    "Let side of cube is a",
    r"coordinates of point 1 \(\left(\frac{a}{2}, 0, \frac{a}{2}\right)\), \(\vec{r}_1 = \frac{a}{2}\hat{i} + \frac{a}{2}\hat{k}\)",
    r"coordinates of point 2 \(\left(0, \frac{a}{2}, \frac{a}{2}\right)\), \(\vec{r}_2 = \frac{a}{2}\hat{j} + \frac{a}{2}\hat{k}\)",
    r"\(\vec{r}_2 - \vec{r}_1 = \frac{a}{2}\hat{j} - \frac{a}{2}\hat{i}\)"))

at(4)

q(7, "Electrostatic Potential and Capacitance",
  p(r"A parallel plate capacitor is of area 6 cm<sup>2</sup> and a separation 3 mm. The gap is filled with three dielectric materials of equal thickness (see figure) with dielectric constants \(K_1 = 10\), \(K_2 = 12\) and \(K_3 = 14\). The dielectric constant of a material which when fully inserted in above capacitor, gives same capacitance would be -",
    img(7, 4, (525, 230, 740, 325), "a capacitor gap of thickness 3 mm divided side by side into three dielectric regions K1, K2 and K3")),
  opts("12", "36", "14", "4"),
  ["A"],
  p(img(7, 4, (185, 420, 380, 545), "three dielectric blocks K1 = 10, K2 = 12, K3 = 14 stacked one above another between two connecting leads, representing three capacitors in parallel"),
    r"\(C_{eq} = \frac{\varepsilon_0}{d}\left(\frac{A}{3} \times 10 + \frac{A}{3} \times 12 + \frac{A}{3} \times 14\right)\)",
    r"If whole slab is replaced by single dielectric K then \(C = \frac{K\varepsilon_0 A}{d}\)",
    r"Now \(\frac{K\varepsilon_0 A}{d} = \frac{\varepsilon_0 A}{d}\left[\frac{10}{3} + \frac{12}{3} + \frac{14}{3}\right]\)",
    r"\(K = 12\)"))

q(8, "System of Particles and Rotational Motion",
  p(r"To mop-clean a floor, a cleaning machine presses a circular mop of radius R vertically down with a total force F and rotates it with a constant angular speed about its axis. If the force F is distributed uniformly over the mop and if coefficient of friction between the mop and the floor is \(\mu\), the torque, applied by the machine on the mop is -"),
  opts(r"\(\mu FR/2\)", r"\(\mu FR/3\)", r"\(\mu FR/6\)", r"\(\frac{2}{3}\mu FR\)"),
  ["D"],
  p(img(8, 4, (190, 1060, 745, 1200), "left, a circular mop pressed on a floor and rotating about its vertical axis; right, a top view of the mop showing an annular element of radius r and width dr, with normal force dN and angular velocity omega"),
    r"\(dN = \frac{F}{\pi R^2} \times 2\pi r\,dr\)",
    r"\(dN = \frac{2Fr\,dr}{R^2}\)",
    r"\(f_k = \mu\,dN\)",
    r"\(f_k = \frac{2Fr}{R^2}\mu\,dr\)",
    r"\(d\tau_{f_k} = f_k \times r\)",
    r"\(d\tau_k = \frac{2F\mu}{R^2}r^2\,dr\)",
    r"\(\tau_k = \int_0^R \frac{2F\mu}{R^2}r^2\,dr\)",
    r"\(= \frac{2F\mu}{R^2}\frac{R^3}{3} = \frac{2F\mu R}{3}\)",
    r"\(\tau_{ext}\) will counter balance the torque by friction \((\tau_k)\)",
    r"\(\therefore \tau_{ext} = \frac{2F\mu R}{3}\)"))

at(5)

q(9, "Work, Energy and Power",
  p(r"A block of mass m is kept on a platform which starts from rest with constant acceleration g/2 upward, as shown in figure. Work done by normal reaction on block in time is -",
    img(9, 5, (500, 545, 745, 635), "a block of mass m resting on a platform, with an upward arrow showing the platform's acceleration a = g/2")),
  opts(r"\(\frac{mg^2t^2}{8}\)", r"\(\frac{3mg^2t^2}{8}\)", r"\(-\frac{mg^2t^2}{8}\)", "0"),
  ["B"],
  p(r"\(N = m\left(g + \frac{g}{2}\right) = \frac{3mg}{2}\)",
    r"\(S = \frac{1}{2} \times \frac{g}{2}t^2\)",
    r"Work done \(= \frac{3mg}{2} \times \frac{g}{4}t^2 = \frac{3mg^2}{8}t^2\)"))

q(10, "Mechanical Properties of Fluids",
  p(r"Water flows into a large tank with flat bottom at the rate of \(10^{-4}\ \text{m}^3\text{s}^{-1}\). Water is also leaking out of a hole of area 1 cm<sup>2</sup> at its bottom. If the height of the water in the tank remains steady, then this height is -"),
  opts("2.9 cm", "5.1 cm", "4 cm", "1.7 cm"),
  ["B"],
  p(r"\(10^{-4} = Ay\)",
    r"\(10^{-4} = 10^{-4} \times \sqrt{2gh}\)",
    r"\(h = \frac{1}{2g} = \frac{100}{2 \times 9.8} = 5.1\) cm"))

q(11, "Magnetism and Matter",
  p(r"A magnet of total magnetic moment \(10^{-2}\hat{i}\ \text{A-m}^2\) is placed in a time varying magnetic field, \(B\hat{i}\ (\cos\omega t)\) where B = 1 Tesla and \(\omega = 0.125\) rad/s. The work done for reversing the direction of the magnetic moment at t = 1 second, is -"),
  opts("0.014 J", "0.028 J", "0.01 J", "0.007 J"),
  ["A", "B", "C", "D"],
  p(r"\(M = 10^{-2}\hat{i}\)",
    r"\(B = 1\cos(0.125t)\,\hat{i}\)",
    r"at t = 1 sec",
    r"\(B = \cos(0.125)\,\hat{i}\)",
    r"\(= \cos\left(\frac{125}{1000}\right)\hat{i} = \cos\left(\frac{1}{8}\right)\hat{i}\)",
    r"\(\approx 0.992\)",
    r"\(W_{ext} = [-MB\cos 180^\circ - (-MB\cos 0^\circ)]\)",
    r"\(= MB + MB = 2MB\)",
    r"\(= 2 \times 10^{-2} \times \cos\left(\frac{1}{8}\right) \approx 0.0198\) J"),
  status="BONUS",
  key="Bonus on review (printed key: option 1)",
  note="W = 2MB cos(ωt) = 2 × 0.01 × cos(0.125 rad) = 0.0198 J, which matches no option (0.014 J would need cos(ωt) = 0.707). The printed working's line cos(1/8) = 1 is corrected to 0.992; all options accepted.")

at(6)

q(12, "Electrostatic Potential and Capacitance",
  p(r"Two electric dipoles, A, B with respective dipole moments \(\vec{d}_A = -4qa\hat{i}\) and \(\vec{d}_B = -2qa\hat{i}\) are placed on the x-axis with a separation R, as shown in the figure. The distance from A at which both of them produce the same potential is -",
    img(12, 6, (490, 565, 780, 630), "points A and B on the x-axis separated by a distance R, with the x-axis pointing to the right")),
  opts(r"\(\frac{\sqrt{2}R}{\sqrt{2} + 1}\)", r"\(\frac{R}{\sqrt{2} + 1}\)", r"\(\frac{\sqrt{2}R}{\sqrt{2} - 1}\)", r"\(\frac{R}{\sqrt{2} - 1}\)"),
  ["C"],
  p(img(12, 6, (185, 725, 530, 775), "dipole A of moment 4qa and dipole B of moment 2qa on the x-axis, both pointing in the negative x direction"),
    "On the x axis in left of A potential due to A and B is positive. But potential due to A is higher than that of B, between A &amp; B sign of potential due to A &amp; B is opposite. So potential can be same only in right of B on x axis.",
    img(12, 6, (185, 855, 530, 935), "dipoles 4qa at A and 2qa at B pointing left, separated by R, with a point P at distance x to the right of B"),
    r"\(-\frac{k\,2qa}{x^2} = -\frac{k\,4qa}{(R + x)^2}\)",
    r"\(\frac{R + x}{x} = \sqrt{2}\)",
    r"\(R + x = x\sqrt{2}\)",
    r"\(x = \frac{R}{\sqrt{2} - 1}\)",
    r"distance from A \(= R + \frac{R}{\sqrt{2} - 1} \Rightarrow \frac{\sqrt{2}R}{\sqrt{2} - 1}\)",
    "NTA has given the answer (1) but answer should be (3)."),
  key="Verified on review (NTA answer as quoted by Career Point: option 1; Career Point: option 3)",
  note="On the axis the potentials of A and B have opposite signs between them and cannot be equal to the left of A, so the point lies beyond B: 4/x^2 = 2/(x - R)^2 gives x = √2R/(√2 - 1), option 3. NTA's option 1 is the point between A and B where the potentials are equal in size but opposite in sign.")

at(7)

q(13, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p("To get output 'I' at R, for the given logic gate circuit the input values must be -",
    img(13, 7, (395, 135, 870, 340), "logic circuit: input X goes through a NOT gate into an OR gate, whose other input is Y; X and the NOT of Y feed a NAND gate; the OR output P and the NAND output Q feed a NOR gate with output R")),
  opts("X = 0, Y = 0", "X = 1, Y = 0", "X = 0, Y = 1", "X = 1, Y = 1"),
  ["B"],
  p(img(13, 7, (185, 440, 660, 670), "the same circuit with the signals labelled: the OR gate receives NOT X and Y, the NAND gate receives X and NOT Y, and their outputs P and Q go to the NOR gate giving R"),
    "Truth Table",
    img(13, 7, (185, 710, 480, 870), "truth table with columns X, Y, NOT X, NOT Y, (NOT X) OR Y, NAND of X and NOT Y, and R; R is 1 only in the row X = 1, Y = 0"),
    r"\(\therefore\) Ans. X = 1, Y = 0"))

q(14, "Electromagnetic Induction",
  p(r"A solid metal cube of edge length 2 cm is moving in a positive y-direction at a constant speed of 6 m/s. There is a uniform magnetic field of 0.1 T in the positive z-direction. The potential difference between the two faces of the cube perpendicular to the x-axis, is -"),
  opts("2 mV", "12 mV", "6 mV", "1 mV"),
  ["B"],
  p(img(14, 7, (180, 1165, 430, 1400), "square cross-section of the cube in the xy-plane with velocity v along +y and magnetic field B out of the page; negative charge collects on the left face and positive charge on the right face, separated by L"),
    "Due to magnetic force on electron charge separation get develop as shown in figure",
    "At steady state",
    r"\(eVB = eE\)",
    r"\(E = VB\)",
    r"Potential difference between two faces \(= EL = VBL\)",
    r"\(= 0.1 \times 6 \times 2 \times 10^{-2}\)",
    r"\(= 12\) mV"))

at(8)

q(15, "Wave Optics",
  p(r"In a Young's double slit experiment with slit separation 0.1 mm, one observes a bright fringe at angle \(\frac{1}{40}\) rad by using light of wavelength \(\lambda_1\). When the light of wavelength \(\lambda_2\) is used a bright fringe is seen at the same angle in the same set up. Given that \(\lambda_1\) and \(\lambda_2\) are in visible range (380 nm to 740 nm), their values are -"),
  opts("400 nm, 500 nm", "625 nm, 500 nm", "380 nm, 500 nm", "380 nm, 525 nm"),
  ["B"],
  p(r"\(d\sin\theta = n\lambda\)",
    r"In question \(\theta = \frac{1}{40}\) which is very small",
    r"\(\therefore \sin\theta = \theta = \frac{1}{40}\)",
    r"\(d \times \theta = n\lambda\)",
    r"\(n = \frac{d\theta}{\lambda} = \frac{0.1\ \text{mm}}{40\lambda}\)",
    r"\(n = \frac{2500}{\lambda}\) nm",
    r"When \(\lambda = 380\)",
    r"\(n_1 = \frac{2500}{380} = 6.578\)",
    r"for \(\lambda = 740\) nm",
    r"\(n_2 = \frac{2500}{740} = 3.378\)",
    r"\(\therefore n = 4, 5, 6\)",
    r"for n = 4, \(\lambda = 625\) nm",
    r"for n = 5, \(\lambda = 500\) nm"))

q(16, "Units and Measurement",
  p(r"The density of a material in SI units is \(128\ \text{kg m}^{-3}\). In certain units in which the unit of length is 25 cm and the unit of mass is 50 g, the numerical value of density of the material is -"),
  opts("40", "640", "16", "410"),
  ["A"],
  p(r"\([\text{Density}] = [ML^{-3}]\)",
    r"\(128\,[\text{kg}][\text{m}]^{-3} = n\,\frac{[50\,\text{kg}]}{1000}\left[\frac{1}{4}\text{m}\right]^{-3}\)",
    r"\(n = 40\)"))

at(9)

q(17, "Nuclei",
  p("Using a nuclear counter the count rate of emitted particles from a radioactive source is measured. At t = 0 it was 1600 counts per second and t = 8 seconds it was 100 counts per second. The count rate observed, as counts per second, at t = 6 seconds is close to -"),
  opts("200", "150", "400", "360"),
  ["A"],
  p(r"\(A_0 = 1600\) cps",
    "at t = 8 second",
    r"\(100 = \frac{1600}{2^n}\)",
    r"\(2^n = 16 = 2^4\)",
    r"\(n = 4 = \frac{8}{T_{1/2}}\)",
    r"\(T_{1/2} = 2\) second",
    "In t = 6 sec number of half life's = 3",
    r"\(\therefore A = \frac{1600}{2^3} = 200\) cps"))

q(18, "Current Electricity",
  p(r"A uniform metallic wire has a resistance of 18 \(\Omega\) and is bent into an equilateral triangle. Then, the resistance between any two vertices of the triangle is -"),
  opts(r"12 \(\Omega\)", r"2 \(\Omega\)", r"4 \(\Omega\)", r"8 \(\Omega\)"),
  ["C"],
  p(r"A uniform wire resistance is 18\(\Omega\). When it is bended into equilateral triangle then length of each side is same and its resistance is \(\frac{18}{3} = 6\Omega\).",
    img(18, 9, (180, 870, 610, 1025), "an equilateral triangle with each side 6 ohm and vertices A and B at the base, redrawn as a 12 ohm resistor in parallel with a 6 ohm resistor between A and B"),
    r"\(R_{eqAB} = \frac{12 \times 6}{12 + 6} = \frac{72}{18} = 4\Omega\)"))

q(19, "Moving Charges and Magnetism",
  p(r"An insulating thin rod of length \(l\) has a linear charge density \(\rho(x) = \rho_0\frac{x}{l}\) on it. The rod is rotated about an axis passing through the origin (x = 0) and perpendicular to the rod. If the rod makes n rotations per second, then the time averaged magnetic moment of the rod is -"),
  opts(r"\(\frac{\pi}{3}n\rho l^3\)", r"\(\frac{\pi}{4}n\rho l^3\)", r"\(n\rho l^3\)", r"\(\pi n\rho l^3\)"),
  ["B"],
  p(img(19, 10, (180, 140, 500, 265), "a charged rod rotating with angular velocity omega about one end, with a small element of width dx marked at distance x from the axis"),
    r"Charge of element \(= dq = \rho\,dx = \frac{\rho_0 x}{l}dx\)",
    r"Magnetic moment of this charge element \(= \frac{dq\,v\,r}{2}\)",
    r"\(dM = \frac{\rho_0 x\,dx}{l} \times \omega x \times \frac{x}{2}\)",
    r"\(dM = \frac{\rho_0\omega x^3\,dx}{2l}\)",
    r"\(M = \int_0^{\ell}\frac{\rho_0\omega x^3\,dx}{2l} = \frac{\rho_0\omega}{2l}\int_0^{\ell}x^3\,dx\)",
    r"\(= \frac{\rho\omega}{2l}\frac{l^4}{4} = \frac{\rho_0\omega l^3}{8}\) (Put \(\omega = 2\pi n\))",
    r"\(= \frac{2\pi n\rho_0\omega l^3}{8} = \frac{\pi}{4}n\rho l^3\)"))

at(10)

q(20, "Ray Optics and Optical Instruments",
  p(r"A plano convex lens of refractive index \(\mu_1\) and focal length \(f_1\) is kept in contact with another plano concave lens of refractive index \(\mu_2\) and focal length \(f_2\). If the radius of curvature of their spherical faces is R each and \(f_1 = 2f_2\), then \(\mu_1\) and \(\mu_2\) are related as -"),
  opts(r"\(3\mu_2 - 2\mu_1 = 1\)", r"\(\mu_1 + \mu_2 = 3\)", r"\(2\mu_1 - \mu_2 = 1\)", r"\(2\mu_2 - \mu_1 = 1\)"),
  ["C"],
  p(r"\(f_1 = 2f_2\)",
    img(20, 10, (580, 1020, 740, 1205), "a plano-convex lens in contact with a plano-concave lens along their flat faces, with focal lengths f1 and f2 marked"),
    r"\(\frac{1}{f_1} = \left(\frac{\mu_1 - 1}{1}\right)\frac{1}{R}\)",
    r"\(\frac{1}{f_2} = \left(\frac{\mu_2 - 1}{1}\right)\left(-\frac{1}{R}\right)\)",
    r"\(f_2 = -\frac{R}{\mu_2 - 1};\quad f_1 = \frac{R}{\mu_1 - 1}\)",
    r"\(f_1 = 2f_2\)",
    r"\(\frac{R}{\mu_1 - 1} = \frac{2R}{\mu_2 - 1}\)",
    r"\(\mu_2 - 1 = 2\mu_1 - 2\)",
    r"\(1 = 2\mu_1 - \mu_2\)"))

at(11)

q(21, "Dual Nature of Radiation and Matter",
  p(r"In an electron microscope, the resolution that can be achieved is of the order of the wavelength of electrons used. To resolve a width of \(7.5 \times 10^{-12}\) m, the minimum electron energy required is close to -"),
  opts("25 keV", "500 keV", "100 keV", "1 keV"),
  ["A"],
  p(img(21, 11, (185, 300, 570, 480), "an object of height d_min at distance f from a lens, with the image formed at distance v on a screen, the image size being 1.22 lambda v / a"),
    r"\(\frac{d}{f} = \frac{1.22}{v}\frac{\lambda v}{a}\)",
    r"\(d = 1.22\frac{\lambda}{a}\)",
    r"\(d_{min}\) is of order of wavelength of light \(= 7.5 \times 10^{-12} = 0.075\) Å",
    r"\(7.5 \times 10^{-12} = \frac{h}{\sqrt{2mKE}}\)",
    r"\(0.075 = \frac{12.26}{\sqrt{KE}}\)",
    r"\(KE = \left(\frac{12.26}{0.075}\right)^2\)",
    r"\(= 25\) keV"))

q(22, "System of Particles and Rotational Motion",
  p(r"A homogeneous solid cylindrical roller of radius R and mass M is pulled on a cricket pitch by a horizontal force. Assuming rolling without slipping, angular acceleration of the cylinder is -"),
  opts(r"\(\frac{F}{2mR}\)", r"\(\frac{2F}{3mR}\)", r"\(\frac{3F}{2mR}\)", r"\(\frac{F}{3mR}\)"),
  ["B"],
  p(img(22, 11, (185, 1040, 430, 1155), "a circular cylinder on the ground with a horizontal force F applied at its centre, and the point of contact A marked"),
    r"\(\tau_{abtA} = I_A\alpha\)",
    r"\(F \times R = \left(\frac{1}{2}MR^2 + MR^2\right)\alpha\)",
    r"\(\alpha = \frac{2F}{3mR}\)",
    "<b>Note :</b> In this question value of force and its point of application is not given so its answer can not be given. We are giving its answer by assuming that F is applied at centre of cylinder."),
  key="Verified on review (printed key: option 2)",
  note="The question does not say where F acts; a roller is pulled by its axle, so F acts at the centre. Torque about the contact point: FR = (3/2)MR^2 α, so α = 2F/(3MR), option 2.")

at(12)

q(23, "Waves",
  p("A string of length 1 m and mass 5 g is fixed at both ends. The tension in the string is 8.0 N. The string is set into vibration using an external vibrator of frequency 100 Hz. The separation between successive nodes on the string is close to -"),
  opts("16.6 cm", "10.0 cm", "20.0 cm", "33.3 cm"),
  ["C"],
  p(r"Speed of wave \(= \sqrt{\frac{T}{\mu}} = \sqrt{\frac{8}{\frac{5 \times 10^{-3}}{1}}} = \sqrt{\frac{8 \times 10^3}{5}} = 40\) m/s",
    r"\(v = F\lambda\)",
    r"\(\lambda = \frac{40}{100}\) metre",
    r"Distance between two consecutive node \(= \frac{\lambda}{2} = \frac{20}{100}\) metre \(= 20\) cm"))

q(24, "Current Electricity",
  p("A 2 W carbon resistor is color coded with green, black, red and brown respectively. The maximum current which can be passed through this resistor is -"),
  opts("0.4 mA", "20 mA", "63 mA", "100 mA"),
  ["B"],
  p("From colour code table",
    img(24, 12, (185, 700, 345, 760), "a colour-coded resistor with the first three bands labelled G, B, R"),
    r"\(R = 50 \times 10^2 = 5000\ \Omega\)",
    "Power = 2 watt",
    r"\(2 = i^2R\)",
    r"\(2 = i^2 \times 5000\)",
    r"\(\frac{0.4}{1000} = i^2\)",
    r"\(i = \frac{2}{100}\) Amp \(= 20\) mA"))

q(25, "Electromagnetic Waves",
  p(r"If the magnetic field of a plane electromagnetic wave is given by (the speed of light = \(3 \times 10^8\) m/s) \(B = 100 \times 10^{-6}\sin\left[2\pi \times 2 \times 10^{15}\left(t - \frac{x}{c}\right)\right]\) then the maximum electric field associated with it is -"),
  opts(r"\(4.5 \times 10^4\) N/C", r"\(4 \times 10^4\) N/C", r"\(6 \times 10^4\) N/C", r"\(3 \times 10^4\) N/C"),
  ["D"],
  p(r"\(B = 100 \times 10^{-6}\sin\left[2\pi \times 2 \times 10^{15}\left(t - \frac{x}{c}\right)\right]\)",
    r"Maximum magnetic field \(= B_0 = 100 \times 10^{-6}\) Tesla",
    r"\(E_0 = cB_0\)",
    r"\(E_0 = 3 \times 10^8 \times 100 \times 10^{-6}\)",
    r"\(= 3 \times 10^4\) N/C"))

at(13)

q(26, "Current Electricity",
  p(r"In the given circuit the cells have zero internal resistance. The currents (in Amperes) passing through resistance \(R_1\) and \(R_2\) respectively, are -",
    img(26, 13, (505, 170, 750, 350), "circuit with two 10 V cells in series along the bottom, their plates oriented so the middle junction is the common positive terminal; resistors R1 = 20 ohm and R2 = 20 ohm hang from the top wire, R1 connected to the middle junction and R2 to the right end")),
  opts("0.5, 0", "0, 1", "1, 2", "2, 2"),
  ["A"],
  p(img(26, 13, (185, 460, 445, 655), "the same circuit with potentials marked: 0 along the top wire and at both outer ends, and 10 at the middle junction between the cells"),
    r"Potential difference across \(R_1 = 10 - 0 = 10\) volt",
    r"i through \(R_1 = \frac{10}{20} = 0.5\) Amp",
    r"Potential difference across \(R_2 = 0 - 0 = 0\) volt",
    r"i through \(R_2 = 0\)"))

q(27, "Thermodynamics",
  p(r"Three Carnot engines operate in series between a heat source at a temperature \(T_1\) and a heat sink at temperature \(T_4\) (see figure). There are two other reservoirs at temperature \(T_2\) and \(T_3\), as shown, with \(T_1 \gt T_2 \gt T_3 \gt T_4\). The three engines are equally efficient if -",
    img(27, 13, (185, 935, 375, 1220), "four reservoirs stacked vertically at temperatures T1, T2, T3, T4 from top to bottom, with engines epsilon-1 between T1 and T2, epsilon-2 between T2 and T3, and epsilon-3 between T3 and T4")),
  opts(r"\(T_2 = (T_1^3T_4)^{1/4};\ T_3 = (T_1T_4^3)^{1/4}\)", r"\(T_2 = (T_1T_4)^{1/2};\ T_3 = (T_1^2T_4)^{1/3}\)",
       r"\(T_2 = (T_1T_4^2)^{1/3};\ T_3 = (T_1^2T_4)^{1/3}\)", r"\(T_2 = (T_1^2T_4)^{1/3};\ T_3 = (T_1T_4^2)^{1/3}\)"),
  ["D"],
  p(img(27, 14, (185, 145, 810, 515), "the same stack of reservoirs with heat Q1 entering engine epsilon-1 from T1, work w1 taken out and heat Q2 passed to T2; the efficiencies are labelled eta1 = 1 - T2/T1, eta2 = 1 - T3/T2, eta3 = 1 - T4/T3"),
    r"efficiency of carnot engines \(= \eta = 1 - \frac{T_2}{T_1}\)",
    r"\(\eta_1 = 1 - \frac{T_2}{T_1}\)",
    r"\(\eta_2 = 1 - \frac{T_3}{T_2}\)",
    r"\(\eta_3 = 1 - \frac{T_4}{T_3}\)",
    r"As \(\eta_1 = \eta_2\)",
    r"\(1 - \frac{T_2}{T_1} = 1 - \frac{T_3}{T_2}\)",
    r"\(T_2 = \sqrt{T_1T_3}\)",
    r"As \(\eta_2 = \eta_3\)",
    r"\(1 - \frac{T_3}{T_2} = 1 - \frac{T_4}{T_3}\)",
    r"\(T_3 = \sqrt{T_2T_4}\)",
    r"As \(\eta_1 = \eta_3\)",
    r"\(1 - \frac{T_2}{T_1} = 1 - \frac{T_4}{T_3}\) Hence \(T_2T_3 = T_1T_4\)",
    r"\(\frac{T_1T_4}{T_3} = \sqrt{T_1T_3} \Rightarrow \frac{T_1^2T_4^2}{T_3^2} = T_1T_3\)",
    r"\(T_3 = (T_1T_4^2)^{1/3}\)",
    r"\((T_1T_4^2)^{1/3} = (T_2T_4)^{1/2}\)",
    r"\(T_1^{2/3}T_4^{4/3} = T_2T_4\)",
    r"\(T_2 = (T_1^2T_4)^{1/3}\)"))

at(15)

q(28, "Current Electricity",
  p(r"A potentiometer wire AB having length L and resistance 12 r is joined to a cell D of emf \(\varepsilon\) and internal resistance r. A cell C having emf \(\varepsilon/2\) and internal resistance 3r is connected. The length AJ at which the galvanometer as shown in figure shows no deflection is \(-\)",
    img(28, 15, (470, 185, 760, 410), "potentiometer wire AB with cell D (emf epsilon, internal resistance r) connected across its ends; cell C (emf epsilon/2, internal resistance 3r) in series with a galvanometer G connects end A to a sliding jockey J on the wire")),
  opts(r"\(\frac{11}{12}L\)", r"\(\frac{13}{24}L\)", r"\(\frac{5}{12}L\)", r"\(\frac{11}{24}L\)"),
  ["B"],
  p(r"y = Potential gradient \(= \frac{iR}{L}\)",
    r"\(= \frac{\varepsilon}{12r + r}\frac{12r}{L}\)",
    r"\(= \frac{12}{13}\frac{\varepsilon}{L}\)",
    r"At balanced condition emf of cell \(= y\ell\)",
    r"\(\frac{\varepsilon}{2} = \frac{12}{13}\frac{\varepsilon}{L} \times \ell\)",
    r"\(\ell = \frac{13}{24}L\)"))

q(29, "Electrostatic Potential and Capacitance",
  p(r"A charge Q is distributed over three concentric spherical shells of radii a, b, c (a \(\lt\) b \(\lt\) c) such that their surface charge densities are equal to one another. The total potential at a point at distance r from their common centre, where r \(\lt\) a, would be -"),
  opts(r"\(\frac{Q(a^2 + b^2 + c^2)}{4\pi\varepsilon_0(a^3 + b^3 + c^3)}\)", r"\(\frac{Q}{4\pi\varepsilon_0(a + b + c)}\)",
       r"\(\frac{Q}{12\pi\varepsilon_0}\frac{ab + bc + ca}{abc}\)", r"\(\frac{Q(a + b + c)}{4\pi\varepsilon_0(a^2 + b^2 + c^2)}\)"),
  ["D"],
  p(img(29, 15, (180, 1160, 420, 1350), "three concentric circles with radii a, b, c from the common centre; the charges on them are called x, y and z"),
    r"\(x + y + z = Q\)",
    r"\(\frac{x}{4\pi a^2} = \frac{y}{4\pi b^2} = \frac{z}{4\pi c^2}\) (surface charge density for all are same)",
    r"\(x : y : z = a^2 : b^2 : c^2\)",
    r"\(x = \frac{a^2Q}{a^2 + b^2 + c^2};\ y = \frac{b^2Q}{a^2 + b^2 + c^2};\ z = \frac{c^2Q}{a^2 + b^2 + c^2}\)",
    r"V at \(r \lt a = \frac{kx}{a} + \frac{ky}{b} + \frac{kz}{c}\)",
    r"\(= \frac{1}{4\pi\varepsilon_0}\left[\frac{Qa}{a^2 + b^2 + c^2} + \frac{Qb}{a^2 + b^2 + c^2} + \frac{Qc}{a^2 + b^2 + c^2}\right]\)",
    r"\(= \frac{Q}{4\pi\varepsilon_0}\left[\frac{a + b + c}{a^2 + b^2 + c^2}\right]\)"))

at(16)

q(30, "System of Particles and Rotational Motion",
  p(r"A piece of wood of mass 0.03 kg is dropped from the top of a 100 m height building. At the same time, a bullet of mass 0.02 kg is fired vertically upward, with a velocity \(100\ \text{ms}^{-1}\), from the ground. The bullet gets embedded in the wood. Then the maximum height to which the combined system reaches above the top of the building before falling below is - (g = 10 ms<sup>-2</sup>)"),
  opts("30 m", "40 m", "20 m", "10 m"),
  ["B"],
  p(img(30, 16, (180, 780, 360, 965), "a 0.03 kg piece of wood at the top of a 100 m height falling down, and a 0.02 kg bullet at the bottom moving up at 100 m/s"),
    "Bullet will collide with piece of wood at t = 1 second",
    "at t = 1 second",
    r"Velocity of piece of wood \(= u = 0 + 10 \times 1 = 10\) m/s",
    r"Velocity of bullet \(= v = 100 - 10 \times 1 = 90\) m/s upward",
    r"from momentum conservation (\(p_i = p_f\))",
    r"\(p_i = 90 \times 0.02 - 0.03 \times 10 = 1.8 - 0.3 = 1.5\)",
    r"\(p_f = (0.03 + 0.02)v_f = 0.05v_f\)",
    r"\(\therefore v_f = \frac{1.5}{0.05} = 30\) m/s",
    r"Height from the point of collision \(H = \frac{30 \times 30}{2 \times 10} = 45\) m",
    r"At time of collision system is h distance below top of tower where \(h = \frac{1}{2} \times 10 \times 1^2 = 5\)",
    r"\(\therefore\) Height above tower \(= 45 - 5 = 40\) metre"))

paper.save()
