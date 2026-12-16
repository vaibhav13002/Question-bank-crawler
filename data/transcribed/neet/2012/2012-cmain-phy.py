"""AIPMT 2012 (Mains), 13 May 2012, code A, Physics (Q1 - Q30 as printed), from Resonance's paper with answers and solutions."""
from transcribe.kit import Paper, opts, p

paper = Paper("2012-cmain-phy")
q, img, at = paper.q, paper.img, paper.at

at(2)

q(1, "Units and Measurement",
  p(r"The dimensions of \((\mu_0\varepsilon_0)^{-1/2}\) are :"),
  opts(r"\([L^{1/2}T^{-1/2}]\)", r"\([L^{-1}T]\)", r"\([LT^{-1}]\)", r"\([L^{1/2}T^{1/2}]\)"),
  ["C"],
  p(r"\((\mu_0\varepsilon_0)^{-1/2} = \frac{1}{\sqrt{\mu_0\varepsilon_0}} = C\) : speed of light",
    r"So dimension \(LT^{-1}\)"))

q(2, "Work, Energy and Power",
  p("A stone is dropped from a height h. It hits the ground with a certain momentum P. If the same stone is dropped from a height 100% more than the previous height, the momentum when it hits the ground will change by :"),
  opts("68%", "41%", "200%", "100%"),
  ["B"],
  p(r"When stone hits the ground momentum \(P = m\sqrt{2gh}\)",
    r"when same stone dropped from 2h (100% of initial) then momentum \(P' = m\sqrt{2g(2h)} = \sqrt{2}P\)",
    "Which is changed by 41% of initial."))

q(3, "Laws of Motion",
  p(r"A car of mass m is moving on a level circular track of radius R. If \(\mu_s\) represents the static friction between the road and tyres of the car, the maximum speed of the car in circular motion is given by :"),
  opts(r"\(\sqrt{\mu_s mRg}\)", r"\(\sqrt{Rg/\mu_s}\)", r"\(\sqrt{mRg/\mu_s}\)", r"\(\sqrt{\mu_s Rg}\)"),
  ["D"],
  p("For smooth driving maximum speed of car v then",
    r"\(\frac{mv^2}{R} = \mu_s mg\)",
    r"\(v = \sqrt{\mu_s Rg}\)"))

q(4, "Work, Energy and Power",
  p(r"A car of mass m starts from rest and accelerates so that the instantaneous power delivered to the car has a constant magnitude \(P_0\). The instantaneous velocity of this car is proportional to :"),
  opts(r"\(t^2P_0\)", r"\(t^{1/2}\)", r"\(t^{-1/2}\)", r"\(\frac{t}{\sqrt{m}}\)"),
  ["B"],
  p(r"Constant power of car \(P_0 = F.V = ma.v\)",
    r"\(P_0 = m\frac{dv}{dt}.v\)",
    r"\(P_0\,dt = mv\,dv\)",
    r"\(P_0.t = \frac{mv^2}{2}\)",
    r"\(v = \sqrt{\frac{2P_0t}{m}}\)",
    r"\(v \propto \sqrt{t}\)"))

at(3)

q(5, "System of Particles and Rotational Motion",
  p(r"A circular platform is mounted on a frictionless vertical axle. Its radius R = 2 m and its moment of inertia about the axle is 200 kgm<sup>2</sup>. it is initially at rest. A 50 kg man stands on the edge of the platform and begins to walk along the edge at the speed of 1 ms<sup>-1</sup> relative to the ground. Time taken by the man to complete one revolution is :"),
  opts(r"\(\pi\) s", r"\(\frac{3\pi}{2}\) s", r"\(2\pi\) s", r"\(\frac{\pi}{2}\) s"),
  ["C"],
  p("using angular momentum conservation",
    r"\(L_i = 0\)",
    r"\(L_f = mvR - I\omega\)",
    r"\(mvR = I\omega\)",
    r"\(\omega = \left(\frac{1}{2}\right)\)",
    r"\((v + \omega R)t = 2\pi R\)",
    r"\(\left(1 + \frac{1}{2} \times 2\right) = 2\pi \times 2\)",
    r"\(t = 2\pi\) sec."))

q(6, "System of Particles and Rotational Motion",
  p("The moment of inertia of a uniform circular disc is maximum about an axis perpendicular to the disc and passing through :",
    img(6, 3, (240, 790, 470, 1000), "a circular disc with its centre A, a point B on the rim, a point C above the centre and a point D to the right of the centre, all marked on the horizontal and vertical diameters")),
  opts("B", "C", "D", "A"),
  ["A"],
  p(r"\(I = I_{cm} + md^2\)",
    "d is maximum for point B so",
    r"\(I_{max}\) about B"))

q(7, "System of Particles and Rotational Motion",
  p("Three masses are placed on the x-axis : 300 g at origin, 500 g at x = 40 cm and 400 g at x = 70 cm. The distance of the centre of mass from the origin is :"),
  opts("40 cm", "45 cm", "50 cm", "30 cm"),
  ["A"],
  p(r"\(X_{cm} = \frac{300 \times (0) + 500(40) + 400 \times 70}{300 + 500 + 400}\)",
    r"\(X_{cm} = \frac{500 \times 40 + 400 \times 70}{1200}\)",
    r"\(X_{cm} = \frac{50 + 70}{3} = \frac{120}{3} = 40\) cm"))

at(4)

q(8, "Gravitation",
  p(r"If \(v_e\) is escape velocity and \(v_0\) is orbital velocity of a satellite for orbit close to the earth's surface, then these are related by :"),
  opts(r"\(v_0 = \sqrt{2}v_e\)", r"\(v_0 = v_e\)", r"\(v_e = \sqrt{2v_0}\)", r"\(v_e = \sqrt{2}v_0\)"),
  ["D"],
  p(r"\(v_e = \sqrt{\frac{2GM}{R}} \Rightarrow v_0 = \sqrt{\frac{GM}{R}}\)",
    r"\(v_e = \sqrt{2}v_0\)"))

q(9, "Gravitation",
  p("Which one of the following plots represents the variation of gravitational field on a particle with distance r due to a thin spherical shell of radius R ? (r is measured from the centre of the spherical shell)"),
  opts(img(9, 4, (200, 495, 470, 645), "graph of F against r: F rises linearly from zero to a maximum at r = R and then falls off as a curve"),
       img(9, 4, (634, 495, 895, 645), "graph of F against r: F is zero for r less than R, jumps to a maximum at r = R and then falls off as a curve"),
       img(9, 4, (200, 690, 470, 835), "graph of F against r: F is constant up to r = R and then falls off as a curve"),
       img(9, 4, (634, 690, 895, 835), "graph of F against r: F rises linearly from zero to a maximum at r = R and then falls off linearly")),
  ["B"],
  p("For r &gt; R",
    r"\(F = \frac{GM}{r^2}\)",
    "For r = R",
    r"\(F = \frac{GM}{R^2}\)",
    "For r &lt; R",
    "F = 0",
    img(9, 4, (170, 1200, 440, 1345), "graph of F against r: F is zero up to r = R, then drops from its maximum value as a decaying curve")))

q(10, "Thermal Properties of Matter",
  p(r"A slab of stone of area 0.36 m<sup>2</sup> and thickness 0.1 m is exposed on the lower surface to steam at 100\(^\circ\)C. A block of ice at 0\(^\circ\)C rests on the upper surface of the slab. In one hour 4.8 kg of ice is melted. The thermal conductivity of slab is :",
    r"(Given latent heat of fusion of ice = \(3.36 \times 10^5\) J kg<sup>-1</sup>) :"),
  opts(r"1.24 J/m/s/\(^\circ\)C", r"1.29 J/m/s/\(^\circ\)C", r"2.05 J/m/s/\(^\circ\)C", r"1.02 J/m/s/\(^\circ\)C"),
  ["A"],
  p(img(10, 5, (95, 120, 540, 255), "a slab of thickness 0.1 m and area A = 0.36 sq m with steam at 100 C on one side and ice at 0 C on the other"),
    "Rate of heat given by steam = Rate of heat taken by ice",
    r"\(\frac{dQ}{dt} = \frac{KA(100 - 0)}{\ell} = m\frac{dL}{dt}\)",
    r"\(\frac{K \times 100 \times 0.36}{0.1} = \frac{4.8 \times 3.36 \times 10^5}{60 \times 60}\)",
    r"K = 1.24 J/m/s/\(^\circ\)C"))

at(5)

q(11, "Thermodynamics",
  p("An ideal gas goes from state A to state B via three different processes as indicated in the P-V diagram :",
    img(11, 5, (440, 590, 660, 780), "P-V diagram with three paths 1, 2 and 3 from state A to state B"),
    r"If \(Q_1, Q_2, Q_3\) indicate the heat absorbed by the gas along the three processes and \(\Delta U_1, \Delta U_2, \Delta U_3\) indicate the change in internal energy along the three processes respectively, then"),
  opts(r"\(Q_1 > Q_2 > Q_3\) and \(\Delta U_1 = \Delta U_2 = \Delta U_3\)",
       r"\(Q_3 > Q_2 > Q_1\) and \(\Delta U_1 = \Delta U_2 = \Delta U_3\)",
       r"\(Q_1 = Q_2 = Q_3\) and \(\Delta U_1 > \Delta U_2 > \Delta U_3\)",
       r"\(Q_3 > Q_2 > Q_1\) and \(\Delta U_1 > \Delta U_2 > \Delta U_3\)"),
  ["A"],
  p("Initial and final condition is same for all process",
    r"\(\Delta U_1 = \Delta U_2 = \Delta U_3\)",
    r"\(\Delta Q = \Delta U + \Delta W\)",
    r"Work done \(\Delta W_1 > \Delta W_2 > \Delta W_3\) (Area of P.V. graph)",
    r"So \(\Delta Q_1 > \Delta Q_2 > \Delta Q_3\)"))

q(12, "Waves",
  p("The equation of a simple harmonic wave is given by",
    r"\[y = 3\sin\frac{\pi}{2}(50t - x)\]",
    "Where x and y are in meters and t is in seconds. The ratio of maximum particle velocity to the wave velocity is"),
  opts(r"\(2\pi\)", r"\(\frac{3}{2}\pi\)", r"\(3\pi\)", r"\(\frac{2}{3}\pi\)"),
  ["B"],
  p(r"\(y = 3\sin\frac{\pi}{2}(50t - x)\)",
    r"\(y = 3\sin\left(25\pi t - \frac{\pi}{2}x\right)\)",
    r"Wave velocity \(v = \frac{\omega}{k} = \frac{25\pi}{\pi/2} = 50\) m/sec.",
    r"\(v_P = \frac{\partial y}{\partial t} = 75\pi\cos\left(25\pi t - \frac{\pi}{2}x\right)\)",
    r"\(v_{p\,max} = 75\pi\)",
    r"then \(\frac{v_{p\,max}}{v} = \frac{75\pi}{50} = \frac{3\pi}{2}\)"))

at(6)

q(13, "Waves",
  p("A train moving at a speed of 220 ms<sup>-1</sup> towards a stationary object, emits a sound of frequency 1000 Hz. Some of the sound reaching the object gets reflected back to the train as echo. The frequency of the echo as detected by the driver of the train is :",
    "(speed of sound in air is 330 ms<sup>-1</sup>)"),
  opts("3500 Hz", "4000 Hz", "5000 Hz", "3000 Hz"),
  ["C"],
  p("Frequency of the echo detected by the driver of the train is",
    r"\(f' = \left(\frac{v + u}{v - u}\right)f\)",
    r"\(f' = \left(\frac{330 + 220}{330 - 220}\right)1000\)",
    "= 5000 Hz"))

q(14, "Electrostatic Potential and Capacitance",
  p("A parallel plate capacitor has a uniform electric field E in the space between the plates. If the distance between the plates is d and area of each plate is A, the energy stored in the capacitor is :"),
  opts(r"\(\frac{1}{2}\varepsilon_0E^2\)", r"\(E^2Ad/\varepsilon_0\)", r"\(\frac{1}{2}\varepsilon_0E^2Ad\)", r"\(\varepsilon_0EAd\)"),
  ["C"],
  p(r"\(U = \frac{1}{2}CV^2\)",
    "V = E.d.",
    r"\(C = \frac{A\varepsilon_0}{d}\)",
    r"\(U = \frac{1}{2}\frac{A\varepsilon_0}{d}(Ed)^2\)",
    r"\(= \frac{1}{2}\frac{A\varepsilon_0E^2d^2}{d}\)"
    ))

at(7)

q(15, "Electric Charges and Fields",
  p(r"Two metallic spheres of radii 1 cm and 3 cm are given charges of \(-1 \times 10^{-2}\) C and \(5 \times 10^{-2}\) C, respectively. If these are connected by a conducting wire, the final charge on the bigger sphere is :"),
  opts(r"\(2 \times 10^{-2}\) C", r"\(3 \times 10^{-2}\) C", r"\(4 \times 10^{-2}\) C", r"\(1 \times 10^{-2}\) C"),
  ["B"],
  p(r"At equilibrium potential of both sphere becomes same if charge of sphere one x and other sphere Q - x then where \(Q = 4 \times 10^{-2}\) C",
    r"\(\frac{kx}{1\text{ cm}} = \frac{k(Q - x)}{3\text{ cm}}\)",
    "3x = Q - x",
    "4x = Q",
    r"\(x = \frac{Q}{4} = \frac{4 \times 10^{-2}}{4}\) C \(= 1 \times 10^{-2}\) C",
    r"\(Q' = Q - x = 3 \times 10^{-2}\) C"))

q(16, "Current Electricity",
  p("The power dissipated in the circuit shown in the figure is 30 Watts. The value of R is :",
    img(16, 7, (380, 635, 580, 800), "a 10 V cell connected across a resistor R and a 5 ohm resistor in parallel")),
  opts(r"\(20\ \Omega\)", r"\(15\ \Omega\)", r"\(10\ \Omega\)", r"\(30\ \Omega\)"),
  ["C"],
  p(r"\(P = \frac{v^2}{R_{eq}}\), v = 10 volt",
    r"\(R_{eq} = \left(\frac{5R}{5 + R}\right)\)",
    "P = 30 W",
    r"\(30 = \frac{(10)^2}{\left(\frac{5R}{5 + R}\right)}\)",
    r"\(\frac{15R}{5 + R} = 10\)",
    "15R = 50 + 10R",
    "5R = 50",
    r"\(R = 10\ \Omega\)"))

at(8)

q(17, "Current Electricity",
  p(r"Cell having an emf \(\varepsilon\) and internal resistance r is connected across a variable external resistance R. As the resistance R is increased, the plot of potential difference V across R is given by :"),
  opts(img(17, 8, (200, 180, 345, 320), "graph of V against R: V starts at emf and decreases as a curve towards zero"),
       img(17, 8, (634, 180, 785, 320), "graph of V against R: V starts at emf and decreases linearly to zero"),
       img(17, 8, (200, 380, 345, 505), "graph of V against R: V starts at zero and rises as a curve approaching the emf"),
       img(17, 8, (634, 370, 785, 505), "graph of V against R: V rises linearly from zero")),
  ["C"],
  p(r"\(I = \left(\frac{\varepsilon}{R + r}\right)\)",
    img(17, 8, (530, 535, 800, 700), "a cell of emf and internal resistance r connected in series with an external resistance R, current I"),
    r"\(V = IR = \left(\frac{\varepsilon}{R + r}\right)R\)",
    r"\(V = \frac{\varepsilon}{\left(1 + \frac{r}{R}\right)}\)",
    r"when R = 0, V = 0, \(R = \infty\), \(V = \varepsilon\)",
    img(17, 8, (595, 790, 760, 935), "graph of V against R: V starts at zero and rises as a curve approaching the emf")))

q(18, "Moving Charges and Magnetism",
  p(r"A proton carrying 1 MeV kinetic energy is moving in a circular path of radius R in uniform magnetic field. What should be the energy of an \(\alpha\)-particle to describe a circle of same radius in the same field ?"),
  opts("2 MeV", "1 MeV", "0.5 MeV", "4 MeV"),
  ["B"],
  p(r"\(R = \frac{\sqrt{2mK}}{qB}\)",
    r"\(q_\alpha = 2q,\ m_\alpha = 4m\)",
    r"\(R_\alpha = \frac{\sqrt{2(4m)K'}}{2qB}\)",
    r"\(\frac{R}{R_\alpha} = \sqrt{\frac{K}{K'}}\) but \(R = R_\alpha\)",
    "then K = K' = 1 MeV"))

at(9)

q(19, "Magnetism and Matter",
  p(r"A magnetic needle suspended parallel to a magnetic field requires \(\sqrt{3}\) J of work to turn it through \(60^\circ\). The torque needed to maintain the needle in this position will be :"),
  opts(r"\(2\sqrt{3}\) J", "3 J", r"\(\sqrt{3}\) J", r"\(\frac{3}{2}\) J"),
  ["B"],
  p(r"\(W = U_{final} - U_{initial} = MB(\cos 0 - \cos 60^\circ)\)",
    r"\(W = \frac{MB}{2} = \sqrt{3}\) J ..... (i)",
    r"\(\tau = \vec{M} \times \vec{B} = MB\sin 60^\circ = \left(\frac{MB\sqrt{3}}{2}\right)\) .....(ii)",
    "From eq. (i) and (ii)",
    r"\(\tau = \frac{2\sqrt{3} \times \sqrt{3}}{2} = 3\) J"))

q(20, "Alternating Current",
  p("The instantaneous values of alternating current and voltages in a circuit are given as",
    r"\[i = \frac{1}{\sqrt{2}}\sin(100\pi t)\text{ ampere}\]",
    r"\[e = \frac{1}{\sqrt{2}}\sin(100\pi t + \pi/3)\text{ Volt}\]",
    "The average power in Watts consumed in the circuit is :"),
  opts(r"\(\frac{1}{4}\)", r"\(\frac{\sqrt{3}}{4}\)", r"\(\frac{1}{2}\)", r"\(\frac{1}{8}\)"),
  ["D"],
  p(r"\(\langle P \rangle = V_{rms}.I_{rms}\cos\phi\)",
    r"\(V_{rms} = \frac{\frac{1}{\sqrt{2}}}{\sqrt{2}} = \frac{1}{2}\) volt",
    r"\(I_{rms} = \frac{\frac{1}{\sqrt{2}}}{\sqrt{2}} = \left(\frac{1}{2}\right)\) A",
    r"\(\cos\phi = \cos\frac{\pi}{3} = \frac{1}{2}\)",
    r"\(\langle P \rangle = \frac{1}{2} \times \frac{1}{2} \times \frac{1}{2} = \frac{1}{8}\) W"))

at(10)

q(21, "Electromagnetic Induction",
  p(r"In a coil of resistance 10 \(\Omega\), the induced current developed by changing magnetic flux through it, is shown in figure as a function of time. The magnitude of change in flux through the coil in Weber is :",
    img(21, 10, (300, 205, 590, 460), "graph of induced current i in amperes against time t: i falls linearly from 4 A at t = 0 to zero at t = 0.1 s")),
  opts("8", "2", "6", "4"),
  ["B"],
  p(r"Area of i - t graph \(= q = \frac{1}{2} \times 0.1 \times 4\)",
    "q = 0.2 C",
    r"\(q = \frac{\Delta\phi}{R}\)",
    r"\(q = 0.2 = \frac{\Delta\phi}{10}\)",
    r"\(\Delta\phi = 2\) weber"))

q(22, "Electromagnetic Waves",
  p("The ratio of amplitude of magnetic field to the amplitude of electric field for an electromagnetic wave propagating in vacuum is equal to :"),
  opts("the speed of light in vacuum", "reciprocal of speed of light in vacuum",
       "the ratio of magnetic permeability to the electric susceptibility of vacuum", "unity"),
  ["B"],
  p(r"\(U = \frac{1}{2}\varepsilon_0E^2 = \frac{1}{2}\frac{B^2}{\mu_0}\)",
    r"\(\varepsilon_0\mu_0 = \frac{B^2}{E^2}\)",
    r"\(\frac{B}{E} = \sqrt{\varepsilon_0\mu_0} = \frac{1}{C}\)"))

at(11)

q(23, "Ray Optics and Optical Instruments",
  p("For the angle of minimum deviation of a prism to be equal to its refracting angle, the prism must be made of a material whose refractive index :"),
  opts(r"lies between \(\sqrt{2}\) and 1", r"lies between 2 and \(\sqrt{2}\)", "is less than 1", "is greater than 2"),
  ["B"],
  p(r"\(\delta_{min} = i + e - A\)",
    r"\(\delta_{min} = A\) then \(2A = i + e\), in case of \(\delta_{min}\), \(i = e\)",
    r"\(2A = 2i\), \(r_1 = r_2 = \frac{A}{2}\)",
    r"\(i = A\)",
    r"then \(1\sin i = n\sin r_1\)",
    r"\(\sin A = n\sin\frac{A}{2}\)",
    r"\(2\sin\frac{A}{2}\cos\frac{A}{2} = n\sin\frac{A}{2}\)",
    r"\(2\cos\frac{A}{2} = n\)",
    r"when \(A = 90^\circ\), then \(n_{min} = \sqrt{2}\)",
    r"\(A = 0\), \(n_{max} = 2\)"))

q(24, "Ray Optics and Optical Instruments",
  p("A rod of length 10 cm lies along the principal axis of a concave mirror of focal length 10 cm in such a way that its end closer to the pole is 20 cm away from the mirror. The length of the image is :"),
  opts("10 cm", "15 cm", "2.5 cm", "5 cm"),
  ["D"],
  p(r"When \(u_1 = -20\) cm",
    img(24, 11, (530, 920, 800, 1075), "a rod AB of length 10 cm on the principal axis of a mirror of focal length 10 cm, end A 20 cm from the mirror"),
    r"\(\frac{1}{v_1} + \frac{1}{20} = \frac{1}{10}\)",
    r"\(\frac{1}{v_1} = \frac{1}{10} - \frac{1}{20} = \frac{1}{20}\)",
    r"\(v_1 = 20\) cm",
    r"When \(u_2 = -30\) cm",
    r"\(\frac{1}{v_2} + \frac{1}{30} = \frac{1}{10}\)",
    r"\(\frac{1}{v_2} = \frac{1}{10} - \frac{1}{30} = \frac{1}{15}\)",
    r"\(v_2 = 15\) cm.",
    r"\(L = v_1 - v_2 = 5\) cm"))

at(12)

q(25, "Dual Nature of Radiation and Matter",
  p("If the momentum of electron is changed by P, then the de Broglie wavelength associated with it changes by 0.5%. The initial momentum of electron will be :"),
  opts("200 P", "400 P", r"\(\frac{P}{200}\)", "100 P"),
  ["A"],
  p(r"\(\lambda = \frac{h}{P}\)",
    r"\(\frac{d\lambda}{\lambda} = -\frac{dp}{P}\)",
    r"\(\frac{0.5}{100} = \frac{P}{P'}\)",
    "P' = 200P"))

q(26, "Dual Nature of Radiation and Matter",
  p("Two radiations of photons energies 1 eV and 2.5 eV, successively illuminate a photosensitive metallic surface of work function 0.5 eV. The ratio of the maximum speeds of the emitted electrons is :"),
  opts("1 : 4", "1 : 2", "1 : 1", "1 : 5"),
  ["B"],
  p(r"\(K.E_{max} = E - W\)",
    r"\(\frac{1}{2}mv_1^2 = (1 - 0.5)\) eV = 0.5 eV",
    r"\(\frac{1}{2}mv_2^2 = (2.5 - 0.5)\) eV = 2 eV",
    r"\(\frac{v_1}{v_2} = \sqrt{\frac{0.5}{2}} = \frac{1}{\sqrt{4}} = \frac{1}{2}\)"))

q(27, "Atoms",
  p(r"The transition from the state n = 3 to n = 1 in a hydrogen like atom results in ultraviolet radiation. Infrared radiation will be obtained in the transition from :"),
  opts(r"\(2 \rightarrow 1\)", r"\(3 \rightarrow 2\)", r"\(4 \rightarrow 2\)", r"\(4 \rightarrow 3\)"),
  ["D"],
  None)

q(28, "Nuclei",
  p(r"The half life of a radioactive nucleus is 50 days. The time interval \((t_2 - t_1)\) between the time \(t_2\) when \(\frac{2}{3}\) of it has decayed and the time \(t_1\) when \(\frac{1}{3}\) of it had decayed is :"),
  opts("30 days", "50 days", "60 days", "15 days"),
  ["B"],
  p(r"\(N_1 = N_0e^{-\lambda t}\), \(N_1 = \frac{1}{3}N_0\)",
    r"\(\frac{N_0}{3} = N_0e^{-\lambda t_2}\) ...........(i)",
    r"\(N_2 = \frac{2}{3}N_0\)",
    r"\(\frac{2}{3}N_0 = N_0e^{-\lambda t_1}\) ........(ii)",
    "From eq. (i) and (ii)",
    r"\(\frac{1}{2} = e^{-\lambda(t_2 - t_1)}\)",
    r"\(\lambda(t_2 - t_1) = \ell n2\)",
    r"\(t_2 - t_1 = \frac{\ell n2}{\lambda} = T_{1/2} = 50\) days"))

at(13)

q(29, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p(r"The input resistance of a silicon transistor is 100 \(\Omega\). Base current is changed by 40 \(\mu\)A which results in a change in collector current by 2 mA. This transistor is used as a common emitter amplifier with a load resistance of 4 K\(\Omega\). The voltage gain of the amplifier is :"),
  opts("2000", "3000", "4000", "1000"),
  ["A"],
  p(r"Voltage gain \(= \frac{V_{out}}{V_{in}} = \frac{I_{out}}{I_{in}} \times \frac{R_{out}}{R_{in}}\)",
    r"\(= \frac{2 \times 10^{-3}}{40 \times 10^{-6}} \times \frac{4 \times 10^3}{100}\)",
    r"\(= 2 \times 1000 = 2000\)"))

q(30, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p("To get an output Y = 1 in given circuit which of the following input will be correct :",
    img(30, 13, (160, 1050, 745, 1210), "an OR gate with inputs A and B whose output feeds an AND gate together with input C, the AND gate output being Y"),
    "<table><tr><th></th><th>A</th><th>B</th><th>C</th></tr>"
    "<tr><td>(1)</td><td>1</td><td>0</td><td>0</td></tr>"
    "<tr><td>(2)</td><td>1</td><td>0</td><td>1</td></tr>"
    "<tr><td>(3)</td><td>1</td><td>1</td><td>0</td></tr>"
    "<tr><td>(4)</td><td>0</td><td>1</td><td>0</td></tr></table>"),
  opts("A = 1, B = 0, C = 0", "A = 1, B = 0, C = 1", "A = 1, B = 1, C = 0", "A = 0, B = 1, C = 0"),
  ["B"],
  p("when A = 1, B = 0, C = 1 then Y = 1"))

paper.save()
