"""NEET (UG) 2018, code QQ, Physics (Q136 - Q180 as printed, Part C), from Resonance's paper with answers and solutions."""
from transcribe.kit import Paper, opts, p

paper = Paper("2018-cqq-phy")
q, img, at = paper.q, paper.img, paper.at

at(46)

q(136, "Thermal Properties of Matter",
  p(r"The power radiated by a black body in P and it radiated maximum energy at wavelength, \(\lambda_0\). If the temperature of the black body is now changes so that it radiates maximum energy at wavelength \(\frac{3}{4}\lambda_0\), the power radiated by it becomes nP. The value of n is :"),
  opts(r"\(\frac{3}{4}\)", r"\(\frac{81}{256}\)", r"\(\frac{256}{81}\)", r"\(\frac{4}{3}\)"),
  ["C"],
  p(r"\(T \propto \frac{1}{\lambda_m} \propto \frac{1}{3/4}\)",
    r"\(T \propto \frac{4}{3}\) times",
    r"\(\frac{dE}{dt} \propto T^4 = \left(\frac{4}{3}\right)^4 = \frac{256}{81}\) times"))

q(137, "Mechanical Properties of Solids",
  p(r"Two wires are made of the same material and have the same volume. The first wire has cross-sectional area A and the second wire has cross-sectional area 3A. If the length of the first wire is increased by \(\Delta\ell\) on applying a force F, how much force is needed to stretch the second wire by the same amount?"),
  opts("9 F", "F", "4 F", "6 F"),
  ["A"],
  p(img(137, 46, (170, 1010, 900, 1200), "wire 1 of area A and length l, and wire 2 of area 3A and length l/3"),
    r"\(x = \frac{F}{k} = \frac{F}{yA/\ell} = \frac{F\ell}{yA}\)",
    r"\(\gamma = \frac{(F/A)}{(\Delta\ell/\ell)} = \frac{F\ell}{A\Delta\ell}\)",
    r"\(\gamma = \frac{(F'/3A)}{(3\Delta\ell/\ell)} = \frac{F'\ell}{9A\Delta\ell}\)",
    "so F' = 9F"))

at(47)

q(138, "Thermodynamics",
  p(r"A sample of 0.1 g of water at 100\(^\circ\)C and normal pressure (1.013 \(\times\) 10<sup>5</sup> Nm<sup>\(-2\)</sup>) requires 54 cal of heat energy to convert to stream at 100\(^\circ\)C. If the volume of the steam produced is 167.1 cc, the change in internal energy of the sample, is :"),
  opts("104.3 J", "84.5 J", "42.2 J", "208.7 J"),
  ["D"],
  p(r"\(V_i = 0.1\) cm<sup>3</sup>, \(V_f = 167.1\) cm<sup>3</sup>",
    r"\(\Delta V = 167\) cm<sup>3</sup> = 167 \(\times\) (10<sup>\(-2\)</sup>)<sup>3</sup> = 167 \(\times\) 10<sup>\(-6\)</sup> m<sup>3</sup>",
    r"\(W = P\Delta V = (167 \times 10^{-6}) \times (10^5) = 16.7\) J",
    r"\(Q = 54 \times 4.2 = 226.8\)",
    r"\(Q = W + \Delta U\)",
    r"\(226.8 = 16.7 + \Delta U\)",
    r"\(\Delta U = 226.8 - 16.7 = 210\) J"))

q(139, "Mechanical Properties of Fluids",
  p("A small sphere of radius 'r' falls from rest in a viscous liquid. As a result, heat is produced due to viscous force. The rate of production of heat when the sphere attains its terminal velocity, is proportional to :"),
  opts(r"r<sup>3</sup>", r"r<sup>4</sup>", r"r<sup>5</sup>", r"r<sup>2</sup>"),
  ["C"],
  p("Rate of heat produced = power loss against viscous force",
    r"\(\frac{dQ}{dt} = f_v \times v = (6\pi\eta rv) \times v\)",
    r"\(\frac{dQ}{dt} = 6\pi\eta rv^2 \propto (r)(r^2)^2\)",
    r"\(\frac{dQ}{dt} \propto r^5\)"))

q(140, "Electric Charges and Fields",
  p("An electron falls from rest through a vertical distance h in a uniform and vertically upward directed electric field E. The direction of electric field is now reversed, keeping its magnitude the same. A proton is allowed to fall from rest in it through the same vertical distance h. The time of fall of the electron, in comparison to the time of falls of the proton is :"),
  opts("smaller", "equal", "10 times greater", "5 times greater"),
  ["A"],
  p(r"\(F = qE \Rightarrow a = \frac{qE}{m}\)",
    r"\(s = at + \frac{1}{2}at^2\)",
    r"\(h = \frac{1}{2}\left(\frac{qE}{m}\right)t^2 \Rightarrow t = \sqrt{\frac{2hm}{qE}}\)",
    r"\(t \propto \sqrt{m}\)",
    "Since mass of electron is less, so time taken will also be smaller."))

at(48)

q(141, "Oscillations",
  p(r"A pendulum is hung from the roof of a sufficiently high building and is moving freely to and fro like a simple harmonic oscillator. The acceleration of the bob of the pendulum is 20 m/s<sup>2</sup> at a distance of 5 m from the mean position. The time period of oscillation is :"),
  opts(r"\(2\pi\) s", "1 s", "2 s", r"\(\pi\) s"),
  ["D"],
  p(r"\(a = \omega_n^2 x\)",
    r"\(20 = \omega_n^2 \times 5 \Rightarrow \omega_n^2 = 4, \omega_n = 2\)",
    r"\(\Rightarrow T = \frac{2\pi}{\omega_n} = \frac{2\pi}{2} = \pi\) second"))

q(142, "Electrostatic Potential and Capacitance",
  p("The electrostatic force between the metal plates of an isolated parallel plate capacitor C having a charge Q and area A, is :"),
  opts("independent of the distance between the plates",
       "inversely proportional to the distance between the plates",
       "proportional to the square root of the distance the plates",
       "linearly proportional to the distance between the plates"),
  ["A"],
  p(r"\(F = \frac{Q^2}{2A\varepsilon_0}\) = Independent of the distance between the plates"))

q(143, "Waves",
  p(r"A tuning fork is used to produce resonance in a glass tube. The length of the air column in this tube can be adjusted by a variable piston. At room temperature of 27\(^\circ\)C two successive resonances are produced at 20 cm and 73 cm of column length. If the frequency of the tuning fork is 320 Hz, the velocity of sound in air at 27\(^\circ\)C is :"),
  opts("330 m/s", "300 m/s", "350 m/s", "339 m/s"),
  ["D"],
  p(r"\(V = 2f_0(\ell_2 - \ell_1) = 2 \times 320\,(0.73 - 0.20)\)",
    r"\(V = 2 \times 320\,(0.53) = 339\) m/sec"))

q(144, "Atoms",
  p("The ratio of kinetic energy to the total energy of an electron in a Bohr orbit of the hydrogen atom, is :"),
  opts("1 : 1", "1 : − 2", "2 : −1", "1 : −1"),
  ["D"],
  p(r"\(KE = \frac{1}{2}mV^2\), Total energy = \(\left(-\frac{1}{2}mV^2\right)\)",
    "So KE : Total energy = 1 : –1"))

at(49)

q(145, "Dual Nature of Radiation and Matter",
  p(r"When the light of frequency \(2v_0\) (where \(v_0\) is threshold frequency), is incident on a metal plate, the maximum velocity of electrons emitted is \(v_1\). When the frequency of the incident radiation is increased to \(5v_0\), the maximum velocity of electrons emitted from the same plate is \(v_2\). The ratio of \(v_1\) to \(v_2\) is :"),
  opts("1 : 2", "2 : 1", "4 : 1", "1 : 4"),
  ["A"],
  p(r"\(KE_{max} = \frac{1}{2}mV_{max}^2 = h(\nu - \nu_{th})\)",
    r"\(\frac{1}{2}mV_1^2 = h(2\nu_0 - \nu_0)\)",
    r"\(\frac{1}{2}mV_2^2 = h(5\nu_0 - \nu_0)\)",
    r"Dividing \(\frac{V_2^2}{V_1^2} = \frac{4}{1} \Rightarrow V_2 = 2V_1 \Rightarrow \frac{V_1}{V_2} = \frac{1}{2}\)"))

q(146, "Nuclei",
  p("For a radioactive material, half-life is 10 minutes. If initially there are 600 number of nuclei, the time taken (in minutes) for the disintegration of 450 nuclei is :"),
  opts("20", "15", "30", "10"),
  ["A"],
  p(r"\(N_0 = 600 \longrightarrow N_f = 600 - 450 = 150\)",
    r"\(N \rightarrow \left(\frac{1}{2}\right)^2 \Rightarrow\) 2 half life periods have been passed",
    r"So \(t = 2t_{1/2} = 2 \times 10 = 20\) minutes"))

q(147, "Dual Nature of Radiation and Matter",
  p(r"An electron of mass m with an initial velocity \(\vec{V} = V_0\hat{i}\) (\(V_0 > 0\)) enters an electric field \(\vec{E} = -E_0\hat{i}\) (\(E_0\) = constant > 0) at t = 0. If \(\lambda_0\) is its de-Broglie wavelength at time t is :"),
  opts(r"\(\frac{\lambda_0}{\left(1 + \frac{eE_0}{mV_0}t\right)}\)", r"\(\lambda_0\)", r"\(\lambda_0 t\)",
       r"\(\lambda_0\left(1 + \frac{eE_0}{mV_0}t\right)\)"),
  ["A"],
  p(r"\(v = u + at \Rightarrow v = v_0 + \left(\frac{eE_0}{m}\right)t\)",
    r"\(\lambda = \frac{h}{P} = \frac{h}{m\left(v_0 + \frac{eE_0}{m}t\right)} = \frac{h}{mv_0\left(1 + \frac{eE_0}{mv_0}t\right)}\)",
    r"\(\lambda = \frac{\lambda_0}{\left(1 + \frac{eE_0}{mv_0}t\right)}\)"))

at(50)

q(148, "Alternating Current",
  p(r"An inductor 20 mH a capacitor 100 \(\mu\)F and a resistor 50 \(\Omega\) are connected in series across a source of emf, V = 10 sin 314 t. The power loss in the circuit is :"),
  opts("0.79 W", "1.13 W", "2.74 W", "0.43 W"),
  ["A"],
  p(r"\(\omega = 100\pi\)",
    r"\(x_L = L\omega = (20 \times 10^{-3})100\pi = 2\pi\)",
    r"\(x_C = \frac{1}{C\omega} = \frac{1}{(100 \times 10^{-6}) \times 100\pi} = 10\pi\)",
    r"\(|z| = \sqrt{(x_L - x_C)^2 + R^2}\)",
    r"\(|z| = \sqrt{(8\pi)^2 + (50)^2}\)",
    r"\(|z| = \sqrt{3140} \approx 56\,\Omega\)",
    r"\(i_0 = \frac{V_0}{|z|} = \frac{10}{56} = 0.18\) A",
    r"\(P = i_{rms}^2 R = \frac{i_0^2 R}{2} = \frac{(0.18)^2 \times 50}{2} = 0.81\) watt"))

q(149, "Moving Charges and Magnetism",
  p(r"A metallic rod of mass per unit length 0.5 kg m<sup>\(-1\)</sup> is lying horizontally on a smooth inclined plane which makes an angle of 30\(^\circ\) with the horizontal. The rod is not allowed to slide down by flowing a current through it when a magnetic field of induction 0.25 T is acting on it in the vertical direction. The current flowing in the rod to keep it stationary is :"),
  opts("7.14 A", "11.32 A", "14.76 A", "5.98 A"),
  ["B"],
  p("For equal",
    r"\(i\ell B\cos\theta = mg\sin\theta\)",
    r"\(i\ell B\cos\theta = (\lambda\ell)g\sin\theta\)",
    r"\(i = \frac{\lambda g}{B}\tan\theta = \frac{0.5 \times 10}{0.25}\tan 30^\circ = 11.56\) A",
    img(149, 51, (170, 235, 550, 465), "a rod on an incline of angle theta with weight mg, the component mg sin theta down the slope, the horizontal magnetic force i l B and its component i l B cos theta up the slope")),
  note="Answer: the printed working uses g = 10 m/s^2 and gives 11.56 A; with g = 9.8 m/s^2 it is 11.32 A, option (2), as the key says.")

at(51)

q(150, "Magnetism and Matter",
  p("A thin diamagnetic rod is placed vertically between the poles of an electromagnet. When the current in the electromagnet is switched on, then the diamagnetic rod is pushed up, out of the horizontal magnetic field. Hence the rod gains gravitational potential energy. The work required to do this comes from :"),
  opts("the current source", "the induced electric field due to the changing magnetic field",
       "the lattice structure of the material of the rod", "the magnetic field"),
  ["A"],
  p("The work required to lift must be coming from the current source which is causing the current to flow through electromagnet"))

q(151, "Moving Charges and Magnetism",
  p(r"Current sensitivity of a moving coil galvanometer is 5 div/mA and its voltage sensitivity (angular deflection per unit voltage applied) is 20 div/V. The resistance of the galvanometer is :"),
  opts(r"40 \(\Omega\)", r"500 \(\Omega\)", r"250 \(\Omega\)", r"25 \(\Omega\)"),
  ["C"],
  p(r"\(\frac{\theta}{i_g} = \frac{5\ \text{div}}{10^{-3}\ \text{A}} = 5000\) div",
    r"\(\frac{\theta}{\Delta V} = 20\ \frac{\text{div}}{\text{volt}}\)",
    r"\((5000\ \text{div/A}) \times \frac{1}{R_g} = 20\left(\frac{\text{div}}{\text{volt}}\right)\)",
    r"\(R_g = \frac{5000}{20} = 250\,\Omega\)"))

at(52)

q(152, "System of Particles and Rotational Motion",
  p(r"A solid sphere is in rolling motion. In rolling motion a body possesses translational kinetic energy (\(K_t\)) as well as rotational kinetic energy (\(K_r\)) simultaneously. The ratio \(K_t : (K_t + K_r)\) for the sphere is :"),
  opts("7 : 10", "2 : 5", "10 : 7", "5 : 7"),
  ["D"],
  p(r"\(KE_t = \frac{1}{2}mV^2\)",
    r"\(KE_{rotation} = \frac{1}{2}I_{cm}\omega^2 = \frac{1}{2}\left(\frac{2}{5}MR^2\right)\left(\frac{V}{R}\right)^2 = \frac{1}{5}mV^2\)",
    r"\(\frac{KE_t}{KE_t + KE_r} = \frac{\frac{1}{2}mV^2}{\frac{1}{2}mV^2 + \frac{1}{5}mV^2} = \frac{5}{7}\)"))

q(153, "Gravitation",
  p(r"The kinetic energies of a planet in an elliptical orbit about the Sun, at positions A, B and C are \(K_A\), \(K_B\) and \(K_C\), respectively. AC is the major axis and SB is perpendicular to AB at the position of the Sun S as shown in the figure. Then",
    img(153, 52, (170, 568, 470, 668), "an elliptical orbit with major axis AC, the Sun S on the axis near A, and B the point on the ellipse directly above S")),
  opts(r"\(K_A \lt K_B \lt K_C\)", r"\(K_B > K_A > K_C\)", r"\(K_B \lt K_A \lt K_C\)", r"\(K_A > K_B > K_C\)"),
  ["D"],
  p(r"\(U = -\frac{GMm}{r}\)",
    "At position A, U = biggest Θve = least",
    "So KE = maximum,",
    "At position C, U = smallest Θve = maximum",
    r"\(\Rightarrow\) KE = minimum",
    r"\(K_A > K_B > K_C\)"))

q(154, "Gravitation",
  p("If the mass of the Sun were ten times smaller and the universal gravitational constant were ten times larger in magnitude, which of the following is not correct?"),
  opts("Raindrops will fall faster.", "'g' on the Earth will not change", "Time period of a simple pendulum on the Earth would decrease.",
       "Walking on the ground would become more difficult."),
  ["B"],
  p(r"\(g = \frac{GM}{R^2} \rightarrow\) 10 times",
    r"\(V_t \propto g \Rightarrow\) 10 times",
    r"\(T = 2\pi\sqrt{\frac{\ell}{g}} \propto \frac{1}{\sqrt{10}}\) times"))

at(53)

q(155, "System of Particles and Rotational Motion",
  p("A solid sphere is rotating freely about its symmetry axis in free space. The radius of the sphere is increased keeping its mass same. Which of the following physical quantities would remain constant for the sphere ?"),
  opts("Angular velocity", "Angular momentum", "Rotational kinetic energy", "Moment of inertia"),
  ["B"],
  p(r"\(\tau_{ext} = 0\), so Angular momentum will remain conserved."))

q(156, "Wave Optics",
  p(r"Unpolarised light is incident from air on a plane surface of a material of refractive index '\(\mu\)'. At a particular angle of incidence 'i', it is found that the reflected and refracted rays are perpendicular to each other. Which of the following options is correct for this situation?"),
  opts("Reflected light is polarised with its electric vector parallel to the plane of incidence",
       r"\(i = \tan^{-1}\left(\frac{1}{\mu}\right)\)",
       r"\(i = \sin^{-1}\left(\frac{1}{\mu}\right)\)",
       "Reflected light is polarised with its electric vector perpendicular to the plane of incidence"),
  ["D"],
  p(r"\(\sin i = \mu\sin(90 - i)\)",
    r"\(\mu = \tan i\)",
    r"\(i = \tan^{-1}(\mu)\)",
    "in this case, the reflected ray will be totally polarized with its electrical vector perpendicular to the plane of incidence.",
    img(156, 53, (160, 1230, 500, 1480), "unpolarised light incident on a surface of index mu, the reflected ray polarised, and the refracted ray at angle r = 90 degrees minus i perpendicular to it")))

at(54)

q(157, "Wave Optics",
  p(r"In Young's double slit experiment the separation d between the slits is 2 mm, the wavelength \(\lambda\) of the light used is 5896 \(\text{\AA}\) and distance D between the screen and slits is 100 cm. It is found that the angular width of the fringes is 0.20\(^\circ\). To increases the fringe angular width to 0.21\(^\circ\) (with same \(\lambda\) and D) the separation between the slits needs to be changed to :"),
  opts("1.8 mm", "1.7 mm", "2.1 mm", "1.9 mm"),
  ["D"],
  p(r"\(\beta = \frac{\lambda D}{d}\), so angle subtended by a fringe \(\theta = \frac{\beta}{D} = \frac{\lambda}{d} \Rightarrow \theta \propto \frac{1}{d}\)",
    r"\(\frac{\theta_1}{\theta_2} = \frac{d_2}{d_1}\)",
    r"\(\frac{0.20^\circ}{0.21^\circ} = \frac{d_2}{2\ \text{mm}}\)",
    r"\(d_2 = 1.90\) mm"))

q(158, "Ray Optics and Optical Instruments",
  p("An astronomical refracting telescope will have large angular magnification and high angular resolution when it has an objective lens of"),
  opts("small focal length and large diameter", "small focal length and small diameter",
       "large focal length and large diameter", "large focal length and small diameter"),
  ["C"],
  p(r"M.P. = \(\frac{f_o}{f_e}\)",
    r"and resolution power = \(\frac{d_0}{1.22\lambda}\)",
    r"For more magnification power (M.P.), \(f_o\) should be more and for more resolution power, \(d_o\) should be large"))

q(159, "Current Electricity",
  p(r"A carbon resistor of (47 \(\pm\) 4.7) k\(\Omega\) is to be marked with rings of different colours for its identification. The colour code sequence will be"),
  opts("Violet – Yellow – Orange – Silver", "Green – Orange – Violet – Gold",
       "Yellow – Green – Violet – Gold", "Yellow – Violet – Orange – Silver"),
  ["D"],
  p(r"\(R = 47 \times 10^3 \pm 10\%\)",
    "B B R O Y Great Britain Very good wife",
    "0 1 2 3 4 5 6 7 8 9",
    r"yellow violet orange \(\pm\) silver"))

at(55)

q(160, "Current Electricity",
  p("A set of 'n' equal resistors, of value 'R' each, are connected in series to a battery of emf 'E' and internal resistance 'R'. The current drawn is I. Now, the 'n' resistors are connected in parallel to the same battery. Then the current drawn from battery becomes 10 I. The value of 'n' is :-"),
  opts("10", "9", "20", "11"),
  ["A"],
  p(r"\(i = \frac{E}{R + nR}\)",
    r"\(i' = \frac{E}{R + R/n} = 10i\) So, \(\frac{1}{n} + 1 = \frac{n+1}{10}\)",
    r"\(\frac{n+1}{n} = \frac{n+1}{10} \Rightarrow n = 10\)"))

q(161, "Current Electricity",
  p("A battery consists of a variable number 'n' of identical cells (having internal resistance 'r' each) which are connected in series. The terminals of the battery are short-circuited and the current I is measured. Which of the graphs shows the correct relationship between I and n?"),
  opts(img(161, 55, (207, 635, 365, 780), "option 1: I against n, a horizontal line (constant)"),
       img(161, 55, (415, 635, 580, 780), "option 2: I against n, a curve rising from the origin and bending upwards"),
       img(161, 55, (630, 635, 800, 780), "option 3: I against n, a curve rising from the origin and bending towards horizontal"),
       img(161, 55, (845, 635, 1015, 780), "option 4: I against n, a straight line through the origin")),
  ["A"],
  p(r"\(i = \frac{n\varepsilon}{nr} = \frac{\varepsilon}{r}\) So, i = constant"))

q(162, "Work, Energy and Power",
  p(r"A body initially at rest and sliding along a frictionless track from a height h (as shown in the figure) Just-completes a vertical circle of diameter AB = D. The height h is equal to",
    img(162, 55, (170, 985, 470, 1165), "a frictionless track descending from height h to the point A at the bottom of a vertical circle of diameter AB")),
  opts(r"\(\frac{3}{2}D\)", r"\(\frac{5}{4}D\)", r"\(\frac{7}{5}D\)", "D"),
  ["B"],
  p(img(162, 56, (170, 85, 420, 225), "a block of mass m at the top of the incline and again at the lowest position at the start of the vertical circle"),
    "Velocity of the block at the lowest position = \\(\\sqrt{2gh}\\)",
    "to just complete the vertical circle :",
    r"\(\sqrt{2gh} = \sqrt{5gr} \Rightarrow h = \frac{5R}{2} = \frac{5\frac{D}{2}}{2} \Rightarrow h = \frac{5D}{4}\)"))

at(56)

q(163, "System of Particles and Rotational Motion",
  p(r"Three objects, A : (a solid sphere), B : (a thin circular disk) and C : (a circular ring), each have the same mass M and radius R. They all spin with the same angular speed \(\omega\) about their own symmetry axes. The amounts of work (W) required to bring them to rest, would satisfy the relation"),
  opts(r"\(W_C > W_B > W_A\)", r"\(W_A > W_C > W_B\)", r"\(W_B > W_A > W_C\)", r"\(W_A > W_B > W_C\)"),
  ["A"],
  p(r"Work required = change in KE = \(\frac{1}{2}I\omega^2\)",
    r"\(I_{sphere} = \frac{2}{5}MR^2\), \(I_{disc} = \frac{MR^2}{2}\), \(I_{ring} = MR^2\)",
    r"so \(KE_{ring} > KE_{disc} > KE_{sphere} \Rightarrow W_C > W_B > W_A\)"))

q(164, "Laws of Motion",
  p("Which one of the following statements is incorrect ?"),
  opts("Rolling friction is smaller than sliding friction.", "Coefficient of sliding friction has dimensions of length.",
       "Frictional force opposes the relative motion.", "Limiting value of static friction is directly proportional to normal reaction."),
  ["B"],
  p("The coefficient of the friction is a non dimensional quantity."))

q(165, "Work, Energy and Power",
  p("A moving block having mass m, collides with another stationary block having mass 4m. The lighter block comes to rest after collision. When the initial velocity of the lighter block is v, then the value of coefficient of restitution (e) will be"),
  opts("0.5", "0.4", "0.8", "0.25"),
  ["D"],
  p("From momentum conservation",
    r"\(mu + 0 = 0 + (4m)V_2 \Rightarrow V_2 = \frac{u}{4}\)",
    r"\(e = \frac{V_2}{u} = \frac{u/4}{u} = \frac{1}{4} = 0.25\)"))

at(57)

q(166, "Electromagnetic Waves",
  p(r"An em wave is propagating in a medium with a velocity \(\vec{V} = V\hat{i}\). The instantaneous oscillating electric field of this em wave is along +y axis. Then the direction of oscillating magnetic field of the em wave will be along"),
  opts("– z direction", "– x direction", "– y direction", "+ z direction"),
  ["D"],
  p(r"\(\hat{c} \rightarrow\) x direction",
    r"\(\hat{E} \rightarrow\) y direction",
    r"\(\hat{B} \rightarrow\) +z direction",
    img(166, 57, (170, 395, 430, 620), "axes with E along +y, the direction of propagation along +x and B drawn along the z axis")))

q(167, "Ray Optics and Optical Instruments",
  p(r"The refractive index of the material of a prism is \(\sqrt{2}\) and the angle of the prism is 30\(^\circ\). One of the two refracting surfaces of the prism is made a mirror inwards, by silver coating. A beam of monochromatic light entering the prism from the other face will retrace its path (after reflection from the silvered surface) if its angle of incidence on the prism is"),
  opts(r"60\(^\circ\)", "zero", r"30\(^\circ\)", r"45\(^\circ\)"),
  ["D"],
  p("To retrace the path, the ray should strike the second surface normally.",
    img(167, 57, (160, 903, 500, 1178), "a prism of angle A = 30 degrees with the second face silvered, a ray entering the first face at incidence i and refracting at r1 to strike the silvered face normally"),
    r"So \(r_2 = 0 \Rightarrow r_1 = A - r_2\)",
    r"\(r_1 = 30 - 0 \Rightarrow r_1 = 30^\circ\)",
    r"\(\sin i = \sqrt{2}\sin 30^\circ \Rightarrow i = 45^\circ\)"))

at(58)

q(168, "Electromagnetic Induction",
  p("The magnetic potential energy stored in a certain inductor is 25 mJ then the current in the inductor is 60 mA. This inductor is of inductance"),
  opts("0.138 H", "13.89 H", "1.389 H", "138.88 H"),
  ["B"],
  p(r"\(U = \frac{1}{2}Li^2\)",
    r"\(25 \times 10^{-3} = \frac{1}{2}L(60 \times 10^{-3})^2 \Rightarrow L = \frac{500}{36} = 13.89\) H"))

q(169, "Ray Optics and Optical Instruments",
  p("An object is placed at a distance of 40 cm from a concave mirror of focal length 15 cm. If the object is displaced through a distance of 20 cm towards the mirror, the displacement of the image will be"),
  opts("30 cm away from the mirror", "36 cm towards the mirror", "30 cm towards the mirror", "36 cm away from the mirror"),
  ["D"],
  p("For initial position of the image",
    img(169, 58, (170, 620, 520, 790), "an object 40 cm from a concave mirror of focal length 15 cm, displaced 20 cm towards the mirror"),
    r"\(\frac{1}{v} + \frac{1}{u} = \frac{1}{f} \Rightarrow \frac{1}{v} + \frac{1}{-40} = \frac{1}{-15} \Rightarrow v = -24\) cm",
    "For final position of image",
    r"\(\frac{1}{v} + \frac{1}{u} = \frac{1}{f} \Rightarrow \frac{1}{v} + \frac{1}{-20} = \frac{1}{-15} \Rightarrow v = -60\)",
    "Displacement of image = 60 – 24 = 36 cm away from the mirror"))

q(170, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p(r"In the circuit shown in the figure, the input voltage \(V_i\) is 20 V, \(V_{BE} = 0\) and \(V_{CE} = 0\). The values of \(I_B\), \(I_C\) and \(\beta\) are given by",
    img(170, 58, (470, 1050, 720, 1260), "a transistor circuit with a 20 V supply, collector resistor R_C = 2 kilo-ohm, and base resistor R_B = 500 kilo-ohm connected to the input V_i, emitter grounded")),
  opts(r"\(I_B = 40\ \mu\)A, \(I_C = 10\) mA, \(\beta = 250\)", r"\(I_B = 40\ \mu\)A, \(I_C = 5\) mA, \(\beta = 125\)",
       r"\(I_B = 20\ \mu\)A, \(I_C = 5\) mA, \(\beta = 250\)", r"\(I_B = 25\ \mu\)A, \(I_C = 5\) mA, \(\beta = 200\)"),
  ["B"],
  p(r"\(i_B = \frac{20 - 0}{500 \times 10^3} = 40\ \mu\)A",
    r"\(V_{CE} = V_{cc} - i_cR_c\)",
    r"\(0 = 20 - (i_c)(4 \times 10^3)\); \(i_c = \frac{20}{4 \times 10^{-3}} = 5\) mA; \(\beta = \frac{i_c}{i_b} = \frac{5 \times 10^{-3}}{40 \times 10^{-6}} = 125\)"),
  note="The printed working uses 4 kilo-ohm for the collector resistance although the figure shows R_C = 2 kilo-ohm; the printed answer (2) matches the key and the working's own arithmetic. With R_C = 2 kilo-ohm and V_CE = 0, I_C would be 10 mA (option 1 has I_B = 40 uA, I_C = 10 mA, beta = 250).",
  status="NEEDS_REVIEW")

at(59)

q(171, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p("In a p-n junction diode, change in temperature due to heating"),
  opts("affects only reverse resistance", "affects the overall V – I characteristics of p-n junction",
       "does not affect resistance of p-n junction", "affects only forward resistance"),
  ["B"],
  p("In p-n junction diode, change in temperature due to heating affect the overall V-I characteristic of a diode"))

q(172, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p("In the combination of the following gates the output Y can be written in terms of inputs A and B as",
    img(172, 59, (400, 480, 800, 632), "gate circuit: NOT A and B go to one AND gate, A and NOT B go to a second AND gate, and the two AND outputs feed an OR gate giving Y")),
  opts(r"\(\overline{A.B}\)", r"\(\overline{A+B}\)", r"\(\overline{A.B} + A.B\)", r"\(A.\overline{B} + \overline{A}.B\)"),
  ["D"],
  p(r"\(y = A.\overline{B} + \overline{A}.B\)"))

q(173, "Motion in a Straight Line",
  p(r"A toy car with charge q moves on a frictionless horizontal plane surface under the influence of a uniform electric field \(\vec{E}\). Due to the force \(q\vec{E}\), its velocity increases from 0 to 6 m/s in one second duration. At that instant the direction of the field is reversed. The car continues to move for two more seconds under the influence of this field. The average velocity and the average speed of the toy car between 0 to 3 seconds are respectively"),
  opts("2 m/s, 4 m/s", "1.5 m/s, 3 m/s", "1 m/s, 3.5 m/s", "1 m/s, 3 m/s"),
  ["D"],
  p(r"\(s = \left(\frac{v + u}{2}\right)t = \left(\frac{6 + 0}{2}\right)(1) = 3\) m",
    r"\(\langle\vec{V}\rangle = \frac{3\hat{i}}{3} = 1\) m/sec",
    r"\(\langle V\rangle = \frac{3 + 3 + 3}{3} = 3\) m/sec"))

at(60)

q(174, "Laws of Motion",
  p(r"A block of mass m is placed on a smooth inclined wedge ABC of inclination \(\theta\) as shown in the figure. The wedge is given an acceleration 'a' towards the right. The relation between a and \(\theta\) for the block to remain stationary on the wedge is",
    img(174, 60, (460, 215, 730, 400), "a block of mass m on the smooth incline AB of a wedge ABC with angle theta at B, the wedge accelerating to the right with acceleration a")),
  opts(r"\(a = \frac{g}{\text{cosec}\,\theta}\)", r"\(a = g\tan\theta\)", r"\(a = g\cos\theta\)", r"\(a = \frac{g}{\sin\theta}\)"),
  ["B"],
  p(r"\(ma\cos\theta = mg\sin\theta\)",
    r"\(a = g\tan\theta\)",
    img(174, 60, (170, 527, 480, 710), "free-body diagram of the block on the wedge: weight mg, the pseudo force ma with its component ma cos theta up the slope, and mg sin theta down the slope")))

q(175, "Experimental Skills",
  p(r"A student measured the diameter of a small steel ball using a screw gauge of least count 0.001 cm. The main scale reading is 5 mm and zero of circular scale division coincides with 25 divisions above the reference level. If screw gauge has a zero error of \(-0.004\) cm, the correct diameter of the ball is"),
  opts("0.521 cm", "0.529 cm", "0.053 cm", "0.525 cm"),
  ["B"],
  p("Measured diameter of ball = Main scale reading + Circular scale reading × least count",
    r"= 5 mm + (25) \(\times\) (0.01 mm) = 5.25 mm",
    "Actual diameter = measured diameter – zero error",
    "= (5.25 mm) – (– 0.04 mm) = 5.29 mm"))

q(176, "System of Particles and Rotational Motion",
  p(r"The moment of the force, \(\vec{F} = 4\hat{i} + 5\hat{j} - 6\hat{k}\) at (2, 0, \(-3\)), about the point (2, \(-2\), \(-2\)), is given by"),
  opts(r"\(-8\hat{i} - 4\hat{j} - 7\hat{k}\)", r"\(-7\hat{i} - 4\hat{j} - 8\hat{k}\)", r"\(-7\hat{i} - 8\hat{j} - 4\hat{k}\)", r"\(-4\hat{i} - \hat{j} - 8\hat{k}\)"),
  ["B"],
  p(r"\(\vec{r} = \overrightarrow{OP} = (2 - 2)\hat{i} + (0 - (-2))\hat{j} + (-3 - (-2))\hat{k}\)",
    r"\(\vec{r} = 2\hat{j} - 1\hat{k}\)",
    r"\(\vec{\tau} = \vec{r} \times \vec{F} = (2\hat{j} - 1\hat{k}) \times (4\hat{i} + 5\hat{j} - 6\hat{k})\)",
    r"\(\vec{\tau} = -7\hat{i} - 4\hat{j} - 8\hat{k}\)"))

at(61)

q(177, "Thermodynamics",
  p("The volume (V) of a monatomic gas varies with its temperature (T), as shown in the graph. The ratio of work done by the gas, to the heat absorbed by it, when it undergoes a change from state A to state B, is",
    img(177, 61, (480, 205, 720, 415), "graph of V against T: a straight line through the origin with the process going from state A to state B along it")),
  opts(r"\(\frac{2}{5}\)", r"\(\frac{2}{7}\)", r"\(\frac{1}{3}\)", r"\(\frac{2}{3}\)"),
  ["A"],
  p(r"\(V \propto T \Rightarrow\) pressure = constant so the process is an isobaric process",
    r"\(\frac{W}{Q} = \frac{nR\Delta T}{n\left(R + \frac{f}{2}R\right)\Delta T} = \frac{1}{1 + \frac{3}{2}} = \frac{2}{5}\)"))

q(178, "Waves",
  p("The fundamental frequency in an open organ pipe is equal to the third harmonic of a closed organ pipe. If the length of the closed organ pipe is 20 cm, the length of the open organ pipe is"),
  opts("13.2 cm", "16 cm", "12.5 cm", "8 cm"),
  ["A"],
  p(r"\(\frac{v}{2\ell_1} = \frac{3v}{4\ell_2} \Rightarrow \ell_1 = \frac{2\ell_2}{3} = \frac{2 \times 20\ \text{cm}}{3} = 13.3\) cm"))

q(179, "Thermodynamics",
  p("The efficiency of an ideal heat engine working between the freezing point and boiling point of water is"),
  opts("26.8 %", "12.5 %", "6.25 %", "20 %"),
  ["A"],
  p(r"\(\eta = 1 - \frac{T_{less}}{T_{more}} = 1 - \frac{273}{373} = 26.8\ \%\)"))

q(180, "Kinetic Theory",
  p(r"At what temperature will the rms sped of oxygen molecules become just sufficient for escaping from the Earth's atmosphere ? ( Given mass of oxygen molecule (m) = 2.76 \(\times\) 10<sup>\(-26\)</sup> kg Boltzmann's constant \(k_B\) = 1.38\(\times\)10<sup>\(-23\)</sup> JK<sup>\(-1\)</sup>)"),
  opts(r"2.508\(\times\)10<sup>4</sup> K", r"1.254\(\times\)10<sup>4</sup> K", r"5.016\(\times\)10<sup>4</sup> K", r"8.360\(\times\)10<sup>4</sup> K"),
  ["D"],
  p(r"\(\sqrt{\frac{3kT}{m_0}} = V_e \Rightarrow \sqrt{\frac{3 \times 1.38 \times 10^{-23} \times T}{2.76 \times 10^{-26}}} = 11.2 \times 10^3\)",
    r"\(\Rightarrow T = 8.36 \times 10^4\) K"))

paper.save()
