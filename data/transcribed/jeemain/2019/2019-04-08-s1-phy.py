"""8 Apr 2019 Shift 1, Physics (Q1-Q30), from Career Point's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2019-04-08-s1-phy")
q, img, at = paper.q, paper.img, paper.at

at(1)

q(1, "System of Particles and Rotational Motion",
  p(r"A thin circular plate of mass M and radius R has its density varying as \(\rho(r) = \rho_0 r\) with \(\rho_0\) as constant and r is the distance from its center. The moment of inertia of the circular plate about an axis perpendicular to the plate and passing through its edge is \(I = aMR^2\). The value of the coefficient a is -"),
  opts(r"\(\frac{3}{2}\)", r"\(\frac{1}{2}\)", r"\(\frac{8}{5}\)", r"\(\frac{3}{5}\)"),
  ["C"],
  p(r"\(M = \int_0^R (\rho_0 r)(2\pi r\,dr) = 2\pi\rho_0 \frac{R^3}{3}\)",
    r"\(I = MR^2 + \int_0^R 2\pi\rho_0 r^4\,dr = MR^2 + \frac{2\pi\rho_0 R^5}{5}\)",
    r"\(I = MR^2 + \frac{3MR^2}{5} = \frac{8MR^2}{5}\)"))

q(2, "Electrostatic Potential and Capacitance",
  p("A solid conducting sphere, having a charge Q, is surrounded by an uncharged conducting hollow spherical shell. Let the potential difference between the surface of the solid sphere and that of the outer surface of the hollow shell be V. If the shell is now given a charge of –4Q, the new potential difference between the same two surface is -"),
  opts("– 2V", "2V", "V", "4V"),
  ["C"],
  p("Shell will produce constant potential. Thus new potential difference = V"))

q(3, "Ray Optics and Optical Instruments",
  p(r"In figure, the optical fiber is \(l\) = 2 m long and has a diameter of d = 20 \(\mu\)m. If a ray of light is incident on one end of the fiber at angle \(\theta_1 = 40^\circ\), the number of reflections it makes before emerging from the other end is close to - (refractive index of fiber is 1.31 and \(\sin 40^\circ = 0.64\))",
    img(3, 1, (420, 1205, 850, 1380), "an optical fiber of diameter d drawn as a long rectangle; a ray enters the lower-left end at 40 degrees to the axis, refracts at angle theta 2 inside and zigzags between the top and bottom walls to the other end")),
  opts("66000", "55000", "45000", "57000"),
  ["D"],
  p(r"\(1 \sin 40 = 1.31 \sin\theta\)",
    r"\(\Rightarrow \sin\theta = \frac{0.64}{1.31} \simeq \frac{1}{2} \Rightarrow \theta = 30^\circ\)",
    r"\(x = \frac{D}{1/\sqrt{3}} = 20\sqrt{3} \times 10^{-6}\ \text{m}\)",
    r"No. of reflections \(= \frac{20}{20\sqrt{3} \times 10^{-6}} \simeq 57000\)"))

at(2)

q(4, "Alternating Current",
  p(r"An alternating voltage \(V(t) = 220 \sin 100\pi t\) volt is applied to a purely resistive load of 50\(\Omega\). The time taken for the current to rise from half of the peak value to the peak value is -"),
  opts("5 ms", "7.2 ms", "3.3 ms", "2.2 ms"),
  ["C"],
  p(r"\(\Delta\phi = \frac{\pi}{3} = (100\pi)\Delta t\)",
    r"\(\Rightarrow \Delta t = \frac{10^3}{300}\ \text{ms} = 3.3\ \text{ms}\)"))

q(5, "Atoms",
  p(r"Radiation coming from transitions n = 2 to n = 1 of hydrogen atoms fall on \(\mathrm{He^+}\) ions in n = 1 and n = 2 states. The possible transition of helium ions as they absorb energy from the radiation is -"),
  opts(r"n = 2 \(\rightarrow\) n = 5", r"n = 2 \(\rightarrow\) n = 3", r"n = 1 \(\rightarrow\) n = 4", r"n = 2 \(\rightarrow\) n = 4"),
  ["D"],
  p(r"for H \(\Delta E = Rhc\left[1 - \frac{1}{4}\right] = \frac{3Rhc}{4}\)",
    r"for He \((1\rightarrow 4)\ \Delta E = Rhc\left(1 - \frac{1}{16}\right)4 = \frac{15}{4}Rhc\)",
    r"\((2\rightarrow 4)\ \Delta E = Rhc\left(\frac{1}{4} - \frac{1}{16}\right)4 = \frac{3}{4}Rhc\)"))

q(6, "Electromagnetic Waves",
  p(r"A plane electromagnetic wave travels in free space along the x-direction. The electric field component of the wave at a particular point of space and time is \(E = 6\ \text{Vm}^{-1}\) along y-direction. Its corresponding magnetic field component, B would be -"),
  opts(r"\(2 \times 10^{-8}\) T along y-direction", r"\(6 \times 10^{-8}\) T along z-direction",
       r"\(2 \times 10^{-8}\) T along z-direction", r"\(6 \times 10^{-8}\) T along x-direction"),
  ["C"],
  p(img(6, 2, (180, 1255, 340, 1335), "axes sketch: E drawn upward, the wave velocity C drawn to the right, and B drawn as a dot in a circle (out of the page)"),
    r"\(B = \frac{E}{C} = \frac{6}{3 \times 10^8} = 2 \times 10^{-8}\ (+z)\)"))

at(3)

q(7, "System of Particles and Rotational Motion",
  p(r"Four particles A, B, C and D with masses \(m_A = m\), \(m_B = 2m\), \(m_C = 3m\) and \(m_D = 4m\) are at the corners of a square. They have accelerations of equal magnitude with directions as shown. The acceleration of the centre of mass of the particles is -",
    img(7, 3, (480, 195, 800, 490), "a square with A at bottom-left, B top-left, C top-right, D bottom-right and X-Y axes at its centre; each corner has an acceleration arrow of magnitude a: A points left, B points up, C points right, D points down")),
  opts("Zero", r"\(a(\hat{i} + \hat{j})\)", r"\(\frac{a}{5}(\hat{i} - \hat{j})\)", r"\(\frac{a}{5}(\hat{i} + \hat{j})\)"),
  ["C"],
  p(r"\(\vec{a}_c = \frac{-ma\hat{i} + 2ma\hat{j} + 3ma\hat{i} - 4ma\hat{j}}{10m} = \frac{a}{5}[\hat{i} - \hat{j}]\)"))

q(8, "Thermal Properties of Matter",
  p(r"Two identical beakers A and B contain equal volumes of two different liquids at 60\(^\circ\)C each and left to cool down. Liquid in A has density of \(8 \times 10^2\ \text{kg/m}^3\) and specific heat of 2000 J kg\(^{-1}\) K\(^{-1}\) while liquid in B has density of \(10^3\ \text{kg m}^{-3}\) and specific heat of 4000 J kg\(^{-1}\) K\(^{-1}\). Which of the following best describes their temperature versus time graph schematically ? (assume the emissivity of both the beakers to be the same)"),
  opts(img(8, 3, (214, 810, 470, 985), "temperature T against time t graph starting at 60 degrees C: a single curve labelled A and B falling and then levelling off slightly above the axis"),
       img(8, 3, (728, 810, 985, 985), "temperature T against time t graph starting at 60 degrees C: two decaying curves, B lying above A, i.e. A cools faster"),
       img(8, 3, (214, 1000, 470, 1175), "temperature T against time t graph starting at 60 degrees C: two decaying curves, A lying above B, i.e. B cools faster"),
       img(8, 3, (728, 1000, 985, 1175), "temperature T against time t graph starting at 60 degrees C: B drops very steeply and flattens at a constant temperature, while A falls more slowly and crosses below it")),
  ["B"],
  p(r"\(-\frac{dT}{dt} = \frac{e\sigma A}{ms} 4T_0^3 (T - T_0) \propto \frac{1}{\rho S}\)",
    r"For A \(\rho s = 800 \times 2000 = 16 \times 10^5\)",
    r"B \(\rho s = 10^3 \times 4000 = 40 \times 10^5\)",
    r"\((\rho s)_B \gt (\rho s)_A \Rightarrow \left(-\frac{dT}{dt}\right)_B \lt \left(-\frac{dT}{dt}\right)_A\)"))

at(4)

q(9, "Current Electricity",
  p(r"For the circuit shown, with \(R_1 = 1.0\ \Omega\), \(R_2 = 2.0\ \Omega\), \(E_1 = 2\text{V}\) and \(E_2 = E_3 = 4\text{V}\), the potential difference between the points ‘a’ and ‘b’ is approximately (in V) -",
    img(9, 4, (470, 170, 810, 390), "circuit with three branches between nodes a (top) and b (bottom): the left branch has R1 and battery E1 (and another R1 at the bottom), the middle branch has R2 and battery E2, the right branch has R1 and battery E3 (with another R1 at the top)")),
  opts("3.7", "2.7", "2.3", "3.3"),
  ["D"],
  p(img(9, 4, (180, 455, 480, 600), "equivalent circuit of three parallel branches, each a battery with a resistor of 2 ohm: batteries of 2 V, 4 V and 4 V"),
    r"\(\frac{\frac{2}{2} + \frac{4}{2} + \frac{4}{2}}{\frac{1}{2} + \frac{1}{2} + \frac{1}{2}} = \Delta V\)",
    r"\(\Delta V = \frac{5}{3/2} = 3.3\ \text{volt}\)"))

q(10, "Electromagnetic Induction",
  p(r"A 20 Henry inductor and coil is connected to a 10 ohm resistance in series as shown in figure. The time at which rate of dissipation of energy (Joule’s heat) across resistance is equal to the rate at which magnetic energy is stored in the inductor, is -",
    img(10, 4, (470, 880, 800, 1040), "series circuit of a battery E, a 10 ohm resistor carrying current i, and a 20 H inductor")),
  opts(r"\(\frac{1}{2}\ln 2\)", r"\(\ln 2\)", r"\(2\ln 2\)", r"\(\frac{2}{\ln 2}\)"),
  ["C"],
  p(r"\(i^2 R = \left(L\frac{di}{dt}\right) i\)",
    r"\(\Rightarrow iR = L\frac{di}{dt} \Rightarrow \frac{di}{dt} = \frac{i}{\tau}\)",
    r"\(e^{-t/\tau} = 1 - e^{-t/\tau}\)",
    r"\(\Rightarrow 2e^{-t/\tau} = 1 \Rightarrow t = \tau\ln 2\)",
    r"\(\tau = \frac{L}{R} = \frac{20}{10} = 2\)",
    r"\(t = 2\ln 2\)"))

at(5)

q(11, "Dual Nature of Radiation and Matter",
  p(r"Two particles move at right angle to each other. Their de-Broglie wavelengths are \(\lambda_1\) and \(\lambda_2\) respectively. The particles suffer perfectly inelastic collision. The de-Broglie wavelength \(\lambda\), of the final particle, is given by -"),
  opts(r"\(\lambda = \frac{\lambda_1 + \lambda_2}{2}\)", r"\(\frac{1}{\lambda^2} = \frac{1}{\lambda_1^2} + \frac{1}{\lambda_2^2}\)",
       r"\(\frac{2}{\lambda} = \frac{1}{\lambda_1} + \frac{1}{\lambda_2}\)", r"\(\lambda = \sqrt{\lambda_1\lambda_2}\)"),
  ["B"],
  p(r"\(P_1^2 + P_2^2 = P^2\)",
    r"\(\Rightarrow \frac{1}{\lambda^2} = \frac{1}{\lambda_1^2} + \frac{1}{\lambda_2^2}\)"))

q(12, "Units and Measurement",
  p(r"In SI units, the dimensions of \(\sqrt{\frac{\epsilon_0}{\mu_0}}\) is -"),
  opts(r"\(A\,T^{-3}\,M\,L^{3/2}\)", r"\(A^{-1}\,T\,M\,L^{3}\)", r"\(A\,T^{2}\,M^{-1}\,L^{-1}\)", r"\(A^{2}\,T^{3}\,M^{-1}\,L^{-2}\)"),
  ["D"],
  p(r"\(\epsilon_0 = M^{-1}A^2L^{-3}T^4\)",
    r"\(\mu_0 = MLT^{-2}A^{-2}\)",
    r"\(\sqrt{\frac{\epsilon_0}{\mu_0}} = [M^{-2}A^4L^{-4}T^6]^{1/2} = M^{-1}A^2L^{-2}T^3\)"))

q(13, "Wave Optics",
  p(r"In an interference experiment the ratio of amplitudes of coherent waves is \(\frac{a_1}{a_2} = \frac{1}{3}\). The ratio of maximum and minimum intensities of fringes will be -"),
  opts("9", "2", "18", "4"),
  ["D"],
  p(r"\(a_1 : a_2 = 1 : 3\)",
    r"\(\frac{A_{max}}{A_{min}} = \frac{1+3}{3-1} = \frac{4}{2}\)",
    r"\(\frac{I_{max}}{I_{min}} = \left(\frac{4}{2}\right)^2 = 4 : 1\)"))

q(14, "Mechanical Properties of Solids",
  p(r"A steel wire having a radius of 2.0 mm, carrying a load of 4 kg, is hanging from a ceiling. Given that \(g = 3.1\pi\ \text{ms}^{-2}\), what will be the tensile stress that would be developed in the wire ?"),
  opts(r"\(5.2 \times 10^6\ \text{Nm}^{-2}\)", r"\(6.2 \times 10^6\ \text{Nm}^{-2}\)", r"\(4.8 \times 10^6\ \text{Nm}^{-2}\)", r"\(3.1 \times 10^6\ \text{Nm}^{-2}\)"),
  ["D"],
  p(r"Stress \(= \frac{Mg}{\pi r^2} = \frac{4(3.1\pi)}{\pi 4 \times 10^{-6}}\)",
    r"\(= 3.1 \times 10^6\ \frac{\text{N}}{\text{m}^2}\)"))

q(15, "Current Electricity",
  p(r"A 200\(\Omega\) resistor has a certain color code. If one replaces the red color by green in the code, the new resistance will be -"),
  opts(r"100 \(\Omega\)", r"500 \(\Omega\)", r"400 \(\Omega\)", r"300 \(\Omega\)"),
  ["B"],
  p(r"Red \(\rightarrow\) Green \(\Rightarrow 200\Omega \rightarrow 500\Omega\)"))

at(6)

q(16, "Mechanical Properties of Fluids",
  p(r"Water from a pipe is coming at a rate of 100 liters per minute. If the radius of the pipe is 5 cm, the Reynolds number for the flow is of the order of - (density of water = 1000 kg/m\(^3\), coefficient of viscosity of water = 1 mPa s)"),
  opts(r"\(10^4\)", r"\(10^3\)", r"\(10^2\)", r"\(10^6\)"),
  ["A"],
  p(r"\(R_e = \frac{dv\rho}{\eta}\)",
    r"\(= \frac{(10^{-1})\left(\frac{10^{-1}}{60}\right)\left(\frac{1}{\pi 25 \times 10^{-4}}\right)(10^3)}{10^{-3}} \simeq 21.2 \times 10^3\)",
    r"Order \(= 10^4\)"))

q(17, "Electric Charges and Fields",
  p(r"The bob of a simple pendulum has mass 2g and a charge of 5.0 \(\mu\)C. It is at rest in a uniform horizontal electric field of intensity 2000 V/m. At equilibrium, the angle that the pendulum makes with the vertical is – (take g = 10 m/s\(^2\))"),
  opts(r"\(\tan^{-1}(5.0)\)", r"\(\tan^{-1}(0.5)\)", r"\(\tan^{-1}(0.2)\)", r"\(\tan^{-1}(2.0)\)"),
  ["B"],
  p(r"\(\tan\theta = \frac{qE}{Mg} = \frac{5 \times 10^{-6} \times 2 \times 10^3}{2 \times 10^{-3} \times 10} = \frac{1}{2}\)",
    r"\(\Rightarrow \theta = \tan^{-1}\left(\frac{1}{2}\right)\)"))

q(18, "Waves",
  p(r"A wire of length 2L, is made by joining two wires A and B of same length but different radii r and 2r and made of the same material. It is vibrating at a frequency such that the joint of the two wires forms a node. If the number of antinodes in wire A is p and that in B is q then the ratio p : q is -",
    img(18, 6, (485, 880, 775, 965), "a wire fixed at both ends: the left half A is thinner (drawn solid black), the right half B is thicker (hatched), each of length L, with the joint in the middle")),
  opts("3 : 5", "4 : 9", "1 : 2", "1 : 4"),
  ["C"],
  p(r"\(f = \frac{N}{2\ell}\sqrt{\frac{T}{\rho\pi r^2}} \Rightarrow N \propto r\)",
    r"\(N_1 : N_2 = r : 2r = 1 : 2\)"))

q(19, "Ray Optics and Optical Instruments",
  p(r"An upright object is placed at a distance of 40 cm in front of a convergent lens of focal length 2 cm. A convergent mirror of focal length 10 cm is placed at a distance of 60 cm on the other side of the lens. The position and size of the final image will be -"),
  opts("40 cm from the convergent lens, twice the size of the object", "20 cm from the convergent mirror, twice the size of the object",
       "40 cm from the convergent mirror, same size as the object", "20 cm from the convergent mirror, same size as the object"),
  ["D"],
  p(img(19, 7, (185, 100, 460, 245), "ray diagram: object 40 cm in front of the lens, convex lens with a 20 cm focal mark, concave mirror of focal length 10 cm placed 60 cm from the lens; rays form an intermediate image 20 cm in front of the mirror and the final image back at the object position"),
    "Image will form at object it self of same size and inverted"),
  status="NEEDS_REVIEW",
  key="NTA answer as quoted by Career Point (Career Point's own answer: bonus)",
  note="Decide between option 4 (NTA) and bonus (Career Point). As printed (lens f = 2 cm) no option fits; the figure shows f = 20 cm, a clear misprint. With f = 20 cm the lens images the object 40 cm beyond it, 20 cm in front of the mirror (its centre of curvature), where the mirror forms a same-size image 20 cm from it: option 4 if that is taken as the final image. Light then passes back through the lens and the true final image is at the object itself (40 cm from the lens, same size), which no option states. Best answer: option 4 with the lens focal length restored to 20 cm, or bonus.")

at(7)

q(20, "Moving Charges and Magnetism",
  p(r"A circular coil having N turns and radius r carries a current I. It is held in the XZ plane in a magnetic field \(B\hat{i}\). The torque on the coil due to the magnetic field is -"),
  opts(r"\(\frac{B\pi r^2 I}{N}\)", "Zero", r"\(B\pi r^2 I\,N\)", r"\(\frac{Br^2 I}{\pi N}\)"),
  ["C"],
  p(img(20, 7, (185, 550, 330, 645), "area vector A drawn upward and magnetic field B drawn to the right, perpendicular to each other"),
    r"\(\tau = NI\pi r^2 B\sin 90^\circ = B\pi r^2 IN\)"))

q(21, "Gravitation",
  p(r"Four identical particles of mass M are located at the corners of a square of side ‘a’. What should be their speed if each of them revolves under the influence of others gravitational field in a circular orbit circumscribing the square ?",
    img(21, 7, (555, 800, 710, 945), "a square of side a inscribed in a circle, with a particle at each of its four corners on the circle")),
  opts(r"\(1.16\sqrt{\frac{GM}{a}}\)", r"\(1.21\sqrt{\frac{GM}{a}}\)", r"\(1.35\sqrt{\frac{GM}{a}}\)", r"\(1.41\sqrt{\frac{GM}{a}}\)"),
  ["A"],
  p(r"\(\frac{Gm^2}{a^2}\left(\sqrt{2} + \frac{1}{2}\right) = \frac{MV^2}{a/\sqrt{2}}\)",
    r"\(\Rightarrow V = \sqrt{\frac{Gm}{a}}\sqrt{1 + \frac{1}{2\sqrt{2}}} = 1.16\sqrt{\frac{Gm}{a}}\)"))

q(22, "Thermal Properties of Matter",
  p(r"A thermally insulated vessel contains 150 g of water at 0\(^\circ\)C. Then the air from the vessel is pumped out adiabatically. A fraction of water turns into ice and the rest evaporates at 0\(^\circ\)C itself. The mass of evaporated water will be closest to – (Latent heat of vaporization of water = \(2.10 \times 10^6\ \text{Jkg}^{-1}\) and Latent heat of fusion of water = \(3.36 \times 10^5\ \text{J kg}^{-1}\))"),
  opts("130 g", "35 g", "150 g", "20 g"),
  ["D"],
  p(r"\(m(2.10 \times 10^6) = (150 - m)(3.36 \times 10^5)\)",
    r"\(\frac{21m}{3.36} + m = 150\)",
    r"\(\Rightarrow m = \frac{3.36 \times 150}{24.36} = 20\text{g}\)"))

at(8)

q(23, "Work, Energy and Power",
  p("A particle moves in one dimension from rest under the influence of a force that varies with the distance travelled by the particle as shown in the figure. The kinetic energy of the particle after it has travelled 3m is -",
    img(23, 8, (470, 360, 790, 630), "graph of force (in N) against distance (in m): constant at 2 N from 0 to 2 m, then rising linearly to 3 N at 3 m")),
  opts("2.5 J", "6.5 J", "4 J", "5 J"),
  ["B"],
  p(r"\(\frac{1}{2}mV^2 = 4 + 2 + 0.5 = 6.5\ \text{J}\)"))

q(24, "Motion in a Plane",
  p(r"Ship A is sailing towards north-east with velocity \(\vec{v} = 30\hat{i} + 50\hat{j}\) km/hr where \(\hat{i}\) points east and \(\hat{j}\), north. Ship B is at a distance of 80 km east and 150 km north of Ship A and is sailing towards west at 10 km/hr. A will be at minimum distance from B in -"),
  opts("4.2 hrs", "2.2 hrs", "2.6 hrs", "3.2 hrs"),
  ["C"],
  p(img(24, 8, (180, 960, 414, 1135), "ship A at the origin with velocity components 30 east and 50 north; ship B 80 km east and 150 km north of A moving west at 10"),
    img(24, 8, (420, 970, 590, 1135), "relative-motion sketch: A's path rising from the origin toward B, with the 80 km horizontal and 100 km and 50 km vertical separations marked"),
    r"\(\vec{V}_{AB} = 40\hat{i} + 50\hat{j}\)",
    r"\(\vec{r}_{BA} = 150\hat{j}\)",
    r"\(t_{min} = \frac{|\vec{V}_{AB} \bullet \vec{r}_{BA}|}{|\vec{V}_{AB}|^2} = 2.6\ \text{hrs}\)"))

at(9)

q(25, "Mechanical Properties of Solids",
  p(r"A boy’s catapult is made of rubber cord which is 42 cm long, with 6 mm diameter of cross-section and of negligible mass. The boy keeps a stone weighing 0.02 kg on it and stretches the cord by 20 cm by applying a constant force. When released, the stone flies off with a velocity of 20 ms\(^{-1}\). Neglect the change in the area of cross-section of the cord while stretched. The Young’s modulus of rubber is closest to -"),
  opts(r"\(10^3\ \text{Nm}^{-2}\)", r"\(10^4\ \text{Nm}^{-2}\)", r"\(10^6\ \text{Nm}^{-2}\)", r"\(10^8\ \text{Nm}^{-2}\)"),
  ["C"],
  p(r"\(\frac{1}{2}Y\left(\frac{\Delta\ell}{\ell}\right)^2 A\ell = \frac{1}{2}mV^2\)",
    r"\(\Rightarrow Y = \frac{mV^2\ell}{A(\Delta\ell)^2}\)",
    r"\(Y = \frac{(0.02)(20)^2(0.42)}{\pi(9 \times 10^{-6})(0.2)^2} \simeq 10^6\)"))

q(26, "Electromagnetic Induction",
  p(r"A thin strip 10 cm long is on a U shaped wire of negligible resistance and it is connected to a spring of spring constant 0.5 Nm\(^{-1}\) (see figure). The assembly is kept in a uniform magnetic field of 0.1 T. If the strip is pulled from its equilibrium position and released, the number of oscillations it performs before its amplitude decreases by a factor of e is N. If the mass of the strip is 50 grams, its resistance 10\(\Omega\) and air drag negligible, N will be close to -",
    img(26, 9, (480, 710, 780, 845), "a U-shaped wire with a spring attached to its closed end and a movable strip 10 cm long across its open end, in a uniform magnetic field B directed into the page (crosses)")),
  opts("50000", "1000", "10000", "5000"),
  ["D"],
  p(r"\(-KX - \frac{v\ell^2B^2}{R} = ma\)",
    r"\(A = A_0 e^{-bt/2m}\)",
    r"\(t = \frac{2mR}{B^2\ell^2} = \frac{2(50 \times 10^{-3})(10)}{(0.1)^2(0.1)^2} = 10^4\)",
    r"\(t = 2\pi\sqrt{m/K} = 2\text{sec} \Rightarrow f = 0.5\text{Hz}\)",
    r"\(N = 5000\)"))

q(27, "Kinetic Theory",
  p(r"If \(10^{22}\) gas molecules each of mass \(10^{-26}\) kg collide with a surface (perpendicular to it) elastically per second over an area 1 m\(^2\) with a speed \(10^4\) m/s, the pressure exerted by the gas molecules will be of the order of -"),
  opts(r"\(10^8\ \text{N/m}^2\)", r"\(10^4\ \text{N/m}^2\)", r"\(10^{16}\ \text{N/m}^2\)", r"\(10^3\ \text{N/m}^2\)"),
  ["A", "B", "C", "D"],
  p(r"\(P = \frac{(2mV)N}{A} = \frac{2(10^{-26})(10^4)10^{22}}{1} = 2\ \frac{\text{N}}{\text{m}^2}\)"),
  status="BONUS",
  key="Bonus on review (NTA answer as quoted by Career Point: option 4; Career Point: bonus)",
  note="P = 2mvN/A = 2 × 10^-26 × 10^4 × 10^22 / 1 = 2 N/m^2, of the order of 1 N/m^2, which matches no option (NTA's 10^3 N/m^2 is off by three orders); all options accepted.")

at(10)

q(28, "Electrostatic Potential and Capacitance",
  p(r"Voltage rating of a parallel plate capacitor is 500 V. Its dielectric can withstand a maximum electric field of \(10^6\) V/m. The plate area is \(10^{-4}\ \text{m}^2\). What is the dielectric constant if the capacitance is 15 pF ? (given \(\epsilon_0 = 8.86 \times 10^{-12}\ \text{C}^2/\text{Nm}^2\))"),
  opts("6.2", "3.8", "4.5", "8.5"),
  ["D"],
  p(r"\(C = \frac{A\epsilon_0 K}{d}\) &amp; \(V = Ed\)",
    r"\(\Rightarrow C = \frac{A\epsilon_0 KE}{V}\)",
    r"\(K = \frac{CV}{A\epsilon_0 E} = \frac{(15 \times 10^{-12})(500)}{10^{-4}(8.86 \times 10^{-12})(10^6)}\)",
    r"\(= 8.5\)"))

q(29, "Electromagnetic Waves",
  p("The wavelength of the carrier waves in a modern optical fiber communication network is close to -"),
  opts("1500 nm", "600 nm", "900 nm", "2400 nm"),
  ["A"],
  p(r"\(\lambda \simeq 1550\text{nm}\) (most widely used wavelength in optical fiber system)"))

q(30, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p(r"The reverse breakdown voltage of a Zener diode is 5.6 V in the given circuit.",
    img(30, 10, (460, 660, 750, 805), "circuit: a 9 V battery in series with a 200 ohm resistor, then a Zener diode (carrying current Iz) in parallel with an 800 ohm load resistor"),
    r"The current \(I_z\) through the Zener is -"),
  opts("7 mA", "10 mA", "17 mA", "15 mA"),
  ["B"],
  p(r"\(i_z = \frac{3.4}{200} - \frac{5.6}{800} = 10\ \text{mA}\)"))

paper.save()
