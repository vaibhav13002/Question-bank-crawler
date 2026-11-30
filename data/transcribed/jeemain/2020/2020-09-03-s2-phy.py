"""3 Sep 2020 Shift 2, Physics (Q1-Q25 as printed), from Resonance's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2020-09-03-s2-phy")
q, img, at = paper.q, paper.img, paper.at

at(3)

q(1, "Current Electricity",
  p(r"Two resistors 400\(\Omega\) and 800\(\Omega\) are connected in series across a 6 V battery. The potential difference measured by a voltmeter of 10k\(\Omega\) across 400\(\Omega\) resistor is close to:"),
  opts("2 V", "1.95 V", "2.05 V", "1.8 V"),
  ["B"],
  p(img(1, 3, (230, 495, 495, 710), "a 6 V battery in series with a 400 ohm and an 800 ohm resistor, with a voltmeter connected across the 400 ohm resistor"),
    "Let voltmeter reading is v",
    r"\(\frac{v}{400} \times 400 + \left(\frac{v}{10000} + \frac{v}{400}\right)800 = 6\)",
    r"\(\Rightarrow v + \frac{8v}{100} + 2v = 6\); \(\frac{77v}{25} = 6\); \(v = \frac{150}{77} = 1.95\) v"))

q(2, "Work, Energy and Power",
  p("A particle is moving unidirectionally on a horizontal plane under the action of a constant power supplying energy source. The displacement (s) &ndash; time (t) graph that describes the motion of the particle is (graphs are drawn schematically and are not to scale):"),
  opts(img(2, 3, (248, 960, 365, 1088), "displacement s against time t: a curve starting at the origin and bending upward, getting steeper with time", level=226),
       img(2, 3, (440, 960, 575, 1088), "displacement s against time t: a curve starting at the origin that rises and flattens out, getting less steep with time", level=226),
       img(2, 3, (645, 950, 780, 1088), "displacement s against time t: a horizontal line at a fixed height above the time axis", level=226),
       img(2, 3, (850, 950, 985, 1088), "displacement s against time t: a straight line rising from the origin", level=226)),
  ["A"],
  p(r"\(P.t = \frac{1}{2}mv^2 \Rightarrow v = \left(\sqrt{\frac{2P}{m}}\right)t^{1/2}\)",
    r"\(s = \int_0^t v\,dt = \sqrt{\frac{2P}{m}}\int_0^t t^{1/2}dt = \sqrt{\frac{2P}{m}} \cdot \frac{t^{3/2}}{3/2}\); \(s = \sqrt{\frac{8P}{9m}} \cdot t^{3/2}\)"))

at(4)

q(3, "Wave Optics",
  p(r"Two light waves having the same wavelength \(\lambda\) in vacuum are in phase initially. Then the first wave travels a path \(L_1\) through a medium of refractive index \(n_1\) while the second wave travels a path of length \(L_2\) through a medium of refractive index \(n_2\). After this the phase difference between the two waves is:"),
  opts(r"\(\frac{2\pi}{\lambda}\left(\frac{L_2}{n_2} - \frac{L_1}{n_1}\right)\)",
       r"\(\frac{2\pi}{\lambda}\left(\frac{L_1}{n_1} - \frac{L_2}{n_2}\right)\)",
       r"\(\frac{2\pi}{\lambda}(n_1L_1 - n_2L_2)\)",
       r"\(\frac{2\pi}{\lambda}(n_2L_1 - n_1L_2)\)"),
  ["C"],
  p("The optical path between any two points is proportional to the time of travel.",
    r"The distance traversed by light in a medium of refractive index \(\mu\) in time t is given by",
    r"\(d = vt\) .....(i)",
    "where v is velocity of light in the medium. The distance traversed by light in a vacuum in this time,",
    r"\(\Delta = ct\)",
    r"\(= c \times \frac{d}{v}\)  [from equation (i)]",
    r"\(= d\frac{c}{v} = \mu d\)  .......(ii)  (Since, \(\mu = \frac{c}{v}\))",
    "This distance is the equivalent distance in vacuum and is called optical path.",
    r"Here, optical path for first ray \(= n_1L_1\)",
    r"Optical path for second ray \(= n_2L_2\)",
    r"Path difference \(= n_1L_1 - n_2L_2\)",
    "Now, phase difference",
    r"\(= \frac{2\pi}{\lambda} \times\) path difference",
    r"\(= \frac{2\pi}{\lambda} \times (n_1L_1 - n_2L_2)\)"))

q(4, "Work, Energy and Power",
  p(r"A block of mass 1.9 kg is at rest at the edge of a table, of height 1 m. A bullet of mass 0.1 kg collides with the block and sticks to it. If the velocity of the bullet is 20 m/s in the horizontal direction just before the collision then the kinetic energy just before the combined system strikes the floor, is [Take g = 10 m/s<sup>2</sup>. Assume there is no rotational motion and loss of energy after the collision is negligible.]"),
  opts("21J", "23 J", "20 J", "19 J"),
  ["A"],
  p("Conservation of linear momentum",
    r"\(0.1 \times 20 = (0.1 + 1.9) \times v\)",
    r"\(v = 1\) m/s",
    "Using work energy theorem",
    r"\(W_g = \Delta k\)",
    r"\(2 \times g \times 1 = k - \frac{1}{2} \times 2 \times 1^2\)",
    r"\(\therefore k = 21\) J"))

at(5)

q(5, "Thermal Properties of Matter",
  p(r"A calorimeter of water equivalent 20 g contains 180 g of water at 25&deg;C. 'm' grams of steam at 100&deg;C is mixed in it till the temperature of the mixture is 31&deg;C. The value of 'm' is close to (Latent heat of water = 540 cal g<sup>&minus;1</sup>, specific heat of water = 1 cal g<sup>&minus;1&deg;</sup>C<sup>&minus;1</sup>)"),
  opts("2", "4", "3.2", "2.6"),
  ["A"],
  p(r"\((200)(31 - 25) = m \times 540 + m(1)(69)\)",
    r"\(1200 = m(609)\)",
    r"\(m \approx 2\)"))

q(6, "Magnetism and Matter",
  p(r"A perfectly diamagnetic sphere has a small spherical cavity at its centre, which is filled with a paramagnetic substance. The whole system is placed in a uniform magnetic field \(\vec{B}\). Then the field inside the paramagnetic substance is:",
    img(6, 5, (560, 505, 665, 605), "a circle representing the diamagnetic sphere with a small point P marked inside it", level=235)),
  opts(r"much large than \(|\vec{B}|\) but opposite to \(\vec{B}\)", "Zero",
       r"much large than \(|\vec{B}|\) but parallel to \(\vec{B}\)", r"\(\vec{B}\)"),
  ["B"],
  p("When magnetic field is applied diamagnetic substance produces magnetic field in opposite direction so net magnetic field will be zero."))

q(7, "System of Particles and Rotational Motion",
  p(img(7, 5, (215, 885, 350, 1045), "a vertical shaft rotating with angular speed omega, with a rod pivoted at its top end and inclined at angle theta to the shaft; the horizontal and vertical pivot forces F_H and F_V are marked on the left of the pivot and the rod length is l"),
    r"A uniform rod of length '\(\ell\)' is pivoted at one of its ends on a vertical shaft of negligible radius. When the shaft rotates at angular speed \(\omega\) the rod makes an angle \(\theta\) with it (see figure). To find \(\theta\) equate the rate of change of angular momentum (direction going into the paper) \(\frac{m\ell^2}{12}\omega^2\sin\theta\) about the centre of mass (CM) to the torque provided by the horizontal and vertical forces \(F_H\) and \(F_V\) about the CM. The value of \(\theta\) is then such that:"),
  opts(r"\(\cos\theta = \frac{2g}{3\ell\omega^2}\)", r"\(\cos\theta = \frac{3g}{2\ell\omega^2}\)",
       r"\(\cos\theta = \frac{g}{2\ell\omega^2}\)", r"\(\cos\theta = \frac{g}{\ell\omega^2}\)"),
  ["B"],
  p(r"Torque of centrifugal force \(\tau_{cf} = dm.x\sin\theta\,\omega^2 x\cos\theta = \frac{m}{\ell}\omega^2\sin\theta\cos\theta\int_0^{\ell}x^2dx\)",
    r"\(\tau_{cf} = \frac{m\ell^2\omega^2\sin\theta\cos\theta}{3}\)",
    r"\(\tau_{mg} = \tau_{cf}\)",
    r"\(mg.\frac{\ell}{2}\sin\theta = \frac{m\ell^2\omega^2\sin\theta\cos\theta}{3}\)",
    r"\(\cos\theta = \frac{3g}{2\ell\omega^2}\)"))

at(6)

q(8, "Electromagnetic Induction",
  p(r"A uniform magnetic field B exists in a direction perpendicular to the plane of a square loop made of a metal wire. The wire has a diameter of 4 mm and a total length of 30 cm. The magnetic field changes with time at a steady rate dB/dt = 0.032 Ts<sup>&minus;1</sup>. The induced current in the loop is close to (Resistivity of the metal wire is \(1.23 \times 10^{-8}\ \Omega\)m)"),
  opts("0.61 A", "0.34 A", "0.43 A", "0.53 A"),
  ["A"],
  p(img(8, 6, (250, 690, 470, 830), "a square loop made of a wire, with an arrow at its lower left end; the wire radius is d/2 = 2 mm"),
    r"Radius = d/2 = 2 mm",
    r"\(R_{wire} = \frac{\rho\ell}{A}\)",
    r"\(\phi = BA\); \(|e| = \frac{d\phi}{dt} = \frac{dB}{dt}(A)\)",
    r"\(i = \frac{e}{R} = \left|\frac{dB}{dt}\right|\frac{(A)^2}{\rho\ell} = \frac{0.032 \times \{\pi \times 2 \times 10^{-3}\}^2}{1.23 \times 10^{-8} \times 4 \times 0.3}\)",
    r"\(= 0.61\) A"))

q(9, "Oscillations",
  p(r"A block of mass m attached to a massless spring is performing oscillatory motion of amplitude 'A' on a frictionless horizontal plane. If half of the mass of the block breaks off when it is passing through its equilibrium point, the amplitude of oscillation for the remaining system become \(fA\). The value of \(f\) is:"),
  opts(r"\(\frac{1}{2}\)", r"\(\frac{1}{\sqrt{2}}\)", r"\(\sqrt{2}\)", "1"),
  ["B"],
  p(r"Remaining energy \(\frac{1}{2}\left(\frac{1}{2}KA^2\right) = \frac{1}{2}KA'^2\)",
    r"\(A' = \frac{A}{\sqrt{2}}\)"))

at(7)

q(10, "Nuclei",
  p(r"The radius R of a nucleus of mass number A can be estimated by the formula \(R = (1.3 \times 10^{-15})A^{1/3}\) m. It follows that the mass density of a nucleus is of the order of: (\(M_{prot.} \cong M_{neut.} \approx 1.67 \times 10^{-27}\) kg)"),
  opts(r"\(10^{10}\) kg m<sup>&minus;3</sup>", r"\(10^{24}\) kg m<sup>&minus;3</sup>", r"\(10^{3}\) kg m<sup>&minus;3</sup>", r"\(10^{17}\) kg m<sup>&minus;3</sup>"),
  ["D"],
  p("Theory Based"))

q(11, "Electrostatic Potential and Capacitance",
  p(r"Concentric metallic hollow spheres of radii R and 4R hold charges \(Q_1\) and \(Q_2\) respectively. Given that surface charge densities of the concentric spheres are equal, the potential difference V(R) &ndash; V(4R) is:"),
  opts(r"\(\frac{Q_2}{4\pi\varepsilon_0R}\)", r"\(\frac{3Q_2}{4\pi\varepsilon_0R}\)", r"\(\frac{3Q_1}{16\pi\varepsilon_0R}\)", r"\(\frac{3Q_1}{4\pi\varepsilon_0R}\)"),
  ["C"],
  p(r"\(V_{inner} = \frac{KQ_1}{R} + \frac{KQ_2}{4R}\)",
    r"\(V_{outer} = \frac{KQ_1}{4R} + \frac{KQ_2}{4R}\)",
    "Potential difference",
    r"\(\Delta V = V_{inner} - V_{outer}\)",
    r"\(= \frac{3}{4}\cdot\frac{KQ_1}{R} = \frac{3}{16\pi\epsilon_0}\cdot\frac{Q_1}{R}\)"))

q(12, "Electromagnetic Waves",
  p(r"The electric field of a plane electromagnetic wave propagating along the x direction in vacuum is \(\vec{E} = E_0\hat{j}\cos(\omega t - kx)\). The magnetic field \(\vec{B}\), at the moment t = 0 is:"),
  opts(r"\(\vec{B} = \frac{E_0}{\sqrt{\mu_0\epsilon_0}}\cos(kx)\,\hat{k}\)",
       r"\(\vec{B} = E_0\sqrt{\mu_0\epsilon_0}\cos(kx)\,\hat{k}\)",
       r"\(\vec{B} = E_0\sqrt{\mu_0\epsilon_0}\cos(kx)\,\hat{j}\)",
       r"\(\vec{B} = \frac{E_0}{\sqrt{\mu_0\epsilon_0}}\cos(kx)\,\hat{j}\)"),
  ["B"],
  p(r"\(B_0 = \frac{E_0}{C} = \frac{E_0}{1/\sqrt{\mu_0\epsilon_0}} = E_0\sqrt{\mu_0\epsilon_0}\)",
    "As the light is propagating in x direction",
    r"&amp;  \(\hat{E} \times \hat{B} \parallel \hat{C}\)",
    r"\(\therefore\ \vec{B}\) should be in \(\hat{k}\) direction"))

at(8)

q(13, "Electrostatic Potential and Capacitance",
  p("Hydrogen ion and singly ionized helium atom are accelerated, from rest, through the same potential difference. The ratio of final speeds of hydrogen and helium ions is close to:"),
  opts("1 : 2", "2 : 1", "5 : 7", "10 : 7"),
  ["B"],
  p(r"\(qV = \frac{1}{2}mv^2\)",
    r"Hence \(v \propto \frac{1}{\sqrt{m}}\)",
    r"\(\frac{v_H}{v_{He}} = \sqrt{\frac{4}{1}} = 2 : 1\)"))

q(14, "Dual Nature of Radiation and Matter",
  p(r"If a semiconductor photodiode can detect a photon with a maximum wavelength of 400 nm, then its band gap energy is: Planck's constant h = \(6.63 \times 10^{-34}\) J.s.", r"Speed of light c = \(3 \times 10^8\) m/s"),
  opts("1.1 eV", "1.5 eV", "2.0 eV", "3.1 eV"),
  ["D"],
  p(r"\(\lambda = 400\) nm",
    r"Band gap \(E_g = \frac{hc}{\lambda} = \frac{1237.5}{400} = 3.09\) eV"))

q(15, "Units and Measurement",
  p("Amount of solar energy received on the earth's surface per unit area per unit time is defined a solar constant. Dimension of solar constant is:"),
  opts(r"\(ML^2T^{-2}\)", r"\(ML^0T^{-3}\)", r"\(M^2L^0T^{-1}\)", r"\(MLT^{-2}\)"),
  ["B"],
  p(r"Solar constant \(= \frac{\text{Energy}}{\text{Time} \cdot \text{Area}}\)",
    r"\(= \frac{M^1L^2T^{-2}}{TL^2} = M^1L^0T^{-3}\)"))

at(9)

q(16, "Dual Nature of Radiation and Matter",
  p(r"Two sources of light emit X-rays of wavelength 1 nm and visible light of wavelength 500 nm, respectively. Both the sources emit light of the same power 200 W. The ratio of the number density of photons of X-rays to the number density of photons of the visible light of the given wavelengths is:"),
  opts("250", r"\(\frac{1}{500}\)", "500", r"\(\frac{1}{250}\)"),
  ["B"],
  p(r"\(P_s\) &ndash; Power of source",
    r"\(P_s = n\frac{hc}{\lambda}\); n = no. of photons emitted /s",
    r"\(\Rightarrow n \propto \lambda \Rightarrow \frac{n_2}{n_1} = \frac{\lambda_2}{\lambda_1} = 1/500\)"),
  key="Verified on review (printed key: option 2)",
  note="The printed question reads 'The ratio of the number density of photons of the visible light of the given wavelengths is:' with words dropped; it is restored to 'of X-rays to the number density of photons of the visible light', the reading the key and solution use. At equal power n is proportional to wavelength, so n(X-ray)/n(visible) = 1/500.")

q(17, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p("Which of the following will NOT be observed when a multimeter (operating in resistance measuring mode) probes connected across a component, are just reversed?"),
  opts("Multimeter shows a deflection, accompanied by a splash of light out of connected component in one direction and NO deflection on reversing the probes if the chosen component is LED",
       "Multimeter shows NO deflection in both cases i.e. before and after reversing the probes is the chosen component is metal wire.",
       "Multimeter shows NO deflection in both cases i.e. before and after reversing the probes if the chosen component is capacitor.",
       "Multimeter shows an equal deflection in both cases i.e., before and after reversing the probes if the chosen component is resistor."),
  ["C"],
  p("Based on Theory"))

q(18, "Gravitation",
  p(r"The mass density of a planet of radius R varies with the distance r from its centre as \(\rho(r) = \rho_0\left(1 - \frac{r^2}{R^2}\right)\). Then the gravitational field is maximum at:"),
  opts(r"\(r = R\)", r"\(r = \frac{1}{\sqrt{3}}\)", r"\(r = \sqrt{\frac{5}{9}}\,R\)", r"\(\sqrt{\frac{3}{4}}\,R\)"),
  ["C"],
  p(img(18, 9, (250, 1080, 455, 1280), "a sphere with a thin concentric spherical shell of thickness dx drawn at radius x inside a dashed sphere of radius r"),
    r"\(dm = \rho \times 4\pi x^2dx = \rho_0\left(1 - \frac{x^2}{r^2}\right) \times 4\pi x^2dx\)",
    r"\(m = 4\pi\rho_0\int_0^r\left(x^2 - \frac{x^4}{R^2}\right)dx\)",
    r"\(m = 4\pi\rho_0\left[\frac{r^3}{3} - \frac{r^5}{5R^2}\right]\)",
    r"\(E = \frac{Gm}{r^2} = \frac{G}{r^2} \times 4\pi\rho_0\left(\frac{r^3}{3} - \frac{r^5}{5R^2}\right)\)",
    r"\(E = 4\pi G\rho_0\left(\frac{r}{3} - \frac{r^3}{5R^2}\right)\)",
    r"E is maximum when \(\frac{dE}{dr} = 0 \Rightarrow \frac{dE}{dr} = 4\pi G\rho_0\left(\frac{1}{3} - \frac{3r^2}{5R^2}\right) = 0\)",
    r"\(\Rightarrow r = \frac{\sqrt{5}}{3}R\)",
    r"\(E_{max} = 4\pi G\rho_0 \times \frac{\sqrt{5}R}{3}\left[\frac{1}{3} - \frac{1}{5} \times \frac{5}{9}\right]\)",
    r"\(E_{max} = \frac{8\sqrt{5}}{27}\pi G\rho_0 R\)"))

at(10)

q(19, "Kinetic Theory",
  p(r"To raise the temperature of a certain mass of gas by 50&deg;C at a constant pressure, 160 calories of heat is required. When the same mass of gas is cooled by 100&deg;C at constant volume, 240 calories of heat is released. How many degrees of freedom does each molecule of this gas have (assume gas to be ideal)?"),
  opts("7", "6", "5", "3"),
  ["B"],
  p("At constant pressure:",
    r"\(\Delta Q = nC_P\Delta T \Rightarrow 160 = nC_P.50\) ...(1)",
    "At constant volume",
    r"\(\Delta Q = nC_V\Delta T \Rightarrow 240 = nC_V.100\) ...(2)",
    "Equation (1) divided by (2)",
    r"\(\frac{160}{240} = \frac{C_P}{C_V}\cdot\frac{50}{100}\)",
    r"\(\frac{C_P}{C_V} = \frac{4}{3} = 1 + \frac{2}{f}\)",
    r"\(f = 6\)"))

at(11)

q(20, "Thermal Properties of Matter",
  p(r"A metallic sphere cools from 50&deg;C to 40&deg;C in 300 s. If atmospheric temperature around is 20&deg;C, then the sphere's temperature after the next 5 minutes will be close to:"),
  opts(r"33&deg;C", r"31&deg;C", r"35&deg;C", r"28&deg;C"),
  ["A"],
  p("Using Newton's Law of cooling",
    r"\(\frac{50 - 40}{5\,\text{Min}} = K\left(\frac{50 + 40}{2} - 20\right)\) ......(i)",
    "Next 5 Min.",
    r"\(\frac{40 - \theta}{5} = K\left(\frac{40 + \theta}{2} - 20\right)\) ......(ii)",
    "Dividing (ii) / (i)",
    r"\(\frac{40 - \theta}{10} = \frac{40 + \theta - 40}{50 + 40 - 40} = \frac{\theta}{50}\)",
    r"\(40 - \theta = \frac{\theta}{5}\)",
    r"\(200 - 5\theta = \theta\)",
    r"\(\therefore \theta = \frac{200}{6} = 33.3^\circ\)C"))

q(21, "Moving Charges and Magnetism",
  p(r"A galvanometer coil has 500 turns and each turn has an average area of \(3 \times 10^{-4}\) m<sup>2</sup>. If a torque of 1.5 Nm is required to keep this coil parallel to a magnetic field when a current of 0.5 A is flowing through it, the strength of the field (in T) is"),
  [],
  {"value": 20, "tolerance": 0},
  p(img(21, 11, (230, 920, 530, 1080), "a circular coil with its area vector A drawn upward and current i in the coil, in a uniform magnetic field B drawn as horizontal arrows pointing left, parallel to the plane of the coil"),
    r"\(\tau = |\vec{M} \times \vec{B}| = NiAB\sin(90^\circ)\)",
    r"\(= NiAB = NiSB\)",
    r"\(\Rightarrow B = \frac{\tau}{NiS} = \frac{1.5}{500 \times 0.5 \times 3 \times 10^{-4}} = 20\)"))

at(12)

q(22, "System of Particles and Rotational Motion",
  p(r"An massless equilateral triangle EFG of side 'a' (As shown in figure) has three particles of mass m situated at its vertices. The moment of inertia of the system about the line EX perpendicular to EG in the plane of EFG is \(\frac{N}{20}\) ma<sup>2</sup> where N is an integer. The value of N is",
    img(22, 12, (555, 235, 670, 360), "an equilateral triangle EFG with side EG of length a along the bottom, E at the lower left and F at the apex, and a vertical line EX drawn upward from E perpendicular to EG", level=235)),
  [],
  {"value": 25, "tolerance": 0},
  p(r"\(I = m \times 0^2 + ma^2 + m\left(\frac{a}{2}\right)^2\)",
    r"\(= \frac{5}{4}ma^2 = \frac{25}{20}ma^2\)",
    r"\(N = 25\)"))

q(23, "Laws of Motion",
  p(r"A block starts moving up an inclined plane of inclination 30&deg; with an initial velocity of \(v_0\). It comes back to its initial position with velocity \(\frac{v_0}{2}\). The value of the coefficient of kinetic friction between the block and the inclined plane is close to \(\frac{I}{1000}\). The nearest integer to I is :"),
  [],
  {"value": 346, "tolerance": 0},
  p(img(23, 12, (225, 835, 720, 1160), "a block of mass m starting at A at the foot of a 30 degree incline with speed V0 up the slope, rising a distance s to the stopping point B, and returning down to A with speed V0/2; the coefficient of friction mu is unknown"),
    "A to B",
    r"\(a_1 = g\sin30^\circ + \mu g\cos30^\circ\)",
    r"\(= \frac{g}{2} + \frac{\mu g\sqrt{3}}{2}\); \(g = 10\) m/s<sup>2</sup>",
    r"\(V_0^2 - 2a_1(s) = 0\)",
    r"\(s = \frac{V_0^2}{a_1}\) ....(i)",
    "B to A",
    r"\(a_2 = \frac{g}{2} - \frac{\mu\sqrt{3}}{2}g\)",
    r"\(\left(\frac{V_0}{2}\right)^2 = 2a_2(s)\)",
    r"\(s = \frac{V_0^2}{4a_2}\) ....(ii)",
    "From equation (i) and (ii)",
    r"\(\frac{V_0^2}{a_1} = \frac{V_0^2}{4a_2}\)",
    r"\(\Rightarrow a_1 = 4a_2\)",
    r"\(\Rightarrow 5 + 5\sqrt{3}\mu = 4\{5 - 5\sqrt{3}\mu\}\)",
    r"\(\Rightarrow 5 + 5\sqrt{3}\mu = 20 - 20\sqrt{3}\mu \Rightarrow 25\sqrt{3}\mu = 15 \Rightarrow \mu = \frac{\sqrt{3}}{5} = 0.346 = \frac{346}{1000}\)",
    r"So, \(\frac{I}{1000} = \frac{346}{1000}\)"))

at(13)

q(24, "Ray Optics and Optical Instruments",
  p(r"When an object is kept at a distance of 30 cm from a concave mirror, the image is formed at a distance of 10cm from the mirror. If the object is moved with a speed of 9 cms<sup>&minus;1</sup>, the speed (in cms<sup>&minus;1</sup>) with which image moves at that instant is"),
  [],
  {"value": 1, "tolerance": 0},
  p("Velocity of image",
    r"\(v_i = -\frac{v^2}{u^2} \times v_0\)",
    r"\(= -\frac{10^2}{30^2}(9)\)",
    r"\(= -1\) cm/sec"))

at(14)

q(25, "Thermodynamics",
  p(r"If minimum possible work is done by a refrigerator in converting 100 grams of water at 0&deg;C to ice, how much heat (in calories) is released to the surroundings at temperature 27&deg;C (Latent heat of ice = 80 Cal/gram) to the nearest integer?"),
  [],
  {"value": 8791, "tolerance": 0},
  p(r"\(Q_2 = mL = 8000\)",
    r"\(\frac{w}{Q_2} = \frac{Q_1 - Q_2}{Q_2} = \frac{T_1 - T_2}{T_2}\)",
    r"\(\frac{Q_1 - 8000}{8000} = \frac{27}{273}\)",
    r"\(Q_1 = 8791\)"))

paper.save()
