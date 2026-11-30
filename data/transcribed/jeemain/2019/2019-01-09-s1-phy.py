"""9 Jan 2019 Shift 1, Physics (Q1-Q30), from Career Point's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2019-01-09-s1-phy")
q, img, at = paper.q, paper.img, paper.at

at(1)

q(1, "Kinetic Theory",
  p(r"A mixture of 2 moles of helium gas (atomic mass = 4u), and 1 mole of argon gas (atomic mass = 40u) is kept at 300 K in a container. The ratio of their rms speeds \(\left[\frac{V_{rms}(\text{helium})}{V_{rms}(\text{argon})}\right]\), is close to :"),
  opts("0.32", "3.16", "2.24", "0.45"),
  ["B"],
  p(r"\(\because V_{rms} = \sqrt{\frac{3RT}{M}}\)",
    "for same temperature",
    r"\(V_{rms} \propto \sqrt{\frac{1}{M}}\)",
    r"\(\Rightarrow \frac{V_{rms}(\text{He})}{V_{rms}(\text{Ar})} = \sqrt{\frac{40}{4}} = \sqrt{10} = 3.16\)"))

q(2, "Wave Optics",
  p("Two coherent sources produce waves of different intensities which interfere. After interference, the ratio of the maximum intensity to the minimum intensity is 16. The intensity of the waves are in the ratio :"),
  opts("25 : 9", "4 : 1", "5 : 3", "16 : 9"),
  ["A"],
  p(r"\(\frac{I_{max}}{I_{min}} = \left(\frac{\sqrt{I_1} + \sqrt{I_2}}{\sqrt{I_1} - \sqrt{I_2}}\right)^2 = 16 = 4^2\)",
    r"\(\Rightarrow \frac{\sqrt{I_1} + \sqrt{I_2}}{\sqrt{I_1} - \sqrt{I_2}} = 4\)",
    r"\(\sqrt{I_1} + \sqrt{I_2} = 4\sqrt{I_1} - 4\sqrt{I_2}\)",
    r"\(\Rightarrow 5\sqrt{I_2} = 3\sqrt{I_1}\)",
    r"\(\frac{I_1}{I_2} = \frac{25}{9}\)"))

at(2)

q(3, "Nuclei",
  p(r"A sample of radioactive material A, that has an activity of 10 mCi (1 Ci = \(3.7 \times 10^{10}\) decays/s), has twice the number of nuclei as another sample of different radioactive material B which has an activity of 20 mCi. The correct choices for half-lives of A and B would then be respectively :"),
  opts("10 days and 40 days", "20 days and 10 days", "5 days and 10 days", "20 days and 5 days"),
  ["D"],
  p(r"\(\because A = \lambda N\)",
    r"\(10 = \lambda_A(2N_0)\) ; \(20 = \lambda_B N_0\)",
    r"\(\Rightarrow \frac{1}{4} = \frac{\lambda_A}{\lambda_B} = \frac{(\lambda_{1/2})_B}{(\lambda_{1/2})_A}\)",
    "Ratio of half life for A and B is 4 : 1",
    "So, option (4) is correct."))

q(4, "Thermal Properties of Matter",
  p(r"Temperature difference of \(120^\circ\)C is maintained between two ends of a uniform rod AB of length 2L. Another bent rod PQ, of same cross-section as AB and length \(\frac{3L}{2}\), is connected across AB (See figure). In steady state, temperature difference between P and Q will be close to :",
    img(4, 2, (335, 622, 890, 792), "a uniform rod AB of length 2L lying horizontally, with a bent rod attached at P and Q: it rises L/4 above AB, runs parallel to AB and comes back down; A to P is L/2, P to Q is L, and Q to B is L/2")),
  opts(r"\(45^\circ\)C", r"\(75^\circ\)C", r"\(35^\circ\)C", r"\(60^\circ\)C"),
  ["A"],
  p(r"\(T_A - T_B = 120^\circ\)C",
    r"\(T_P - T_Q = ?\)",
    r"\(\because R_{th} = \frac{1}{K}\frac{L}{A}\)",
    r"\(R_{th} = \frac{1}{KA}\left(\frac{L}{4}\right) = R\) (Let us say)",
    img(4, 2, (430, 1190, 800, 1305), "equivalent thermal resistance circuit: A to P is 2R, P to Q is 4R in parallel with the bent rod (R in series with 4R in series with R), and Q to B is 2R"),
    r"\((R_{eq})_{AB} = 6.4\,R\)",
    r"\(i_{th} = \frac{120}{6.4R}\) ; \(V_{PQ} = \frac{6R}{10R} \cdot \frac{120R}{6.4R} = \frac{72}{6.4R} = 45^\circ\)C"))

at(3)

q(5, "Ray Optics and Optical Instruments",
  p("A convex lens is put 10 cm from a light source and it makes a sharp image on a screen, kept 10 cm from the lens. Now a glass block (refractive index 1.5) of 1.5 cm thickness is placed in contact with the light source. To get the sharp image again, the screen is shifted by a distance d. Then d is :"),
  opts("0.55 cm towards the lens", "0", "0.55 cm away from the lens", "1.1 cm away from the lens"),
  ["C"],
  p(r"\(u = -10\), \(v = 10\)",
    r"\(\Rightarrow f = 5\) cm",
    r"Shift due to slab \(= t\left(1 - \frac{1}{\mu}\right)\)",
    r"\(= 1.5\left(1 - \frac{1}{1.5}\right) = 1.5 \times \frac{1}{3} = 0.5\) cm",
    "Now for lens",
    r"\(u = -9.5\) cm, \(f = 5\) cm",
    r"\(\frac{1}{v} - \frac{1}{u} = \frac{1}{f}\)",
    r"\(\frac{1}{v} - \frac{1}{-9.5} = \frac{1}{5}\)",
    r"\(\frac{1}{v} = \frac{1}{5} - \frac{1}{9.5}\)",
    r"\(v = \frac{5 \times 9.5}{4.5} = \frac{95}{9}\) cm",
    r"\(v = 10.55\) cm",
    "So, screen is shifted away from lens by 0.55 cm."))

q(6, "Electric Charges and Fields",
  p(r"For a uniformly charged ring of radius R, the electric field on its axis has the largest magnitude at a distance h from its centre. Then value of h is :"),
  opts(r"\(R\sqrt{2}\)", r"\(R\)", r"\(\frac{R}{\sqrt{5}}\)", r"\(\frac{R}{\sqrt{2}}\)"),
  ["D"],
  p(r"\(E = \frac{kQx}{(R^2 + x^2)^{3/2}}\)",
    r"For \(E_{max}\)",
    r"\(\frac{dE}{dx} = 0\)",
    r"On solving we get \(x = \frac{R}{\sqrt{2}}\)",
    "So, option (4) is correct."))

at(4)

q(7, "Current Electricity",
  p(r"Drift speed of electrons, when 1.5 A of current flows in a copper wire of cross section 5 mm\(^2\), is v. If electron density in copper is \(9 \times 10^{28}\)/m\(^3\) the value of v in mm/s is close to (Take charge of electron to be = \(1.6 \times 10^{-19}\) C)"),
  opts("0.02", "0.2", "3", "2"),
  ["A"],
  p(r"Since \(I = n e A V_d\)",
    r"\(1.5 = 9 \times 10^{28} \times 1.6 \times 10^{-19} \times 5 \times 10^{-6}\,V\)",
    r"\(\Rightarrow V = \frac{1.5}{9 \times 1.6 \times 5 \times 10^3}\) m/s",
    r"\(V = \frac{0.3}{9 \times 1.6}\) mm/s",
    r"\(V = \frac{1}{48}\) mm/s",
    r"\(\simeq 0.02\) mm/s",
    "Option (1) is correct."))

q(8, "Electromagnetic Waves",
  p(r"A plane electromagnetic wave of frequency 50 MHz travels in free space along the positive x-direction. At a particular point in space and time, \(\vec{E} = 6.3\,\hat{j}\) V/m. The corresponding magnetic field \(\vec{B}\), at that point will be"),
  opts(r"\(18.9 \times 10^{-8}\,\hat{k}\) T", r"\(2.1 \times 10^{-8}\,\hat{k}\) T",
       r"\(18.9 \times 10^{8}\,\hat{k}\) T", r"\(6.3 \times 10^{-8}\,\hat{k}\) T"),
  ["B"],
  p(r"\(\vec{E} = 6.3\,\hat{j}\) V/m",
    r"\(\because |\vec{E}| = |\vec{B}| \cdot C\)",
    r"\(\Rightarrow |\vec{B}| = \frac{6.3}{3 \times 10^8} = 2.1 \times 10^{-8}\) T",
    r"Direction of wave is in direction of \(\vec{E} \times \vec{B}\)",
    "So, option (2) is correct"))

at(5)

q(9, "Thermodynamics",
  p("A gas can be taken from A to B via two different processes ACB and ADB.",
    img(9, 5, (525, 140, 700, 270), "a P-V diagram with a square: A at the lower left, C directly above A, D to the right of A and B at the upper right; ACB goes up from A to C and then right to B, ADB goes right from A to D and then up to B"),
    "When path ACB is used 60 J of heat flows into the system and 30 J of work is done by the system. If path ADB is used work done by the system is 10 J. The heat flow into the system in path ADB is :"),
  opts("40 J", "20 J", "100 J", "80 J"),
  ["A"],
  p("For Path ACB",
    r"\(Q = 60\) J",
    r"\(W = 30\) J",
    r"\(\because Q = \Delta U + W\)",
    r"\(\Rightarrow \Delta U = 30\) J",
    r"Now, \(\Delta U_{ACB} = \Delta U_{ADB} = 30\) J",
    "For Path ADB :-",
    r"\(\Delta U = 30\) J",
    r"\(W = 10\) J",
    r"\(\Rightarrow Q = \Delta U + W = 40\) J",
    "Option (1) is correct."))

q(10, "Electrostatic Potential and Capacitance",
  p(r"A parallel plate capacitor is made of two square plates of side 'a', separated by a distance d (d \(\ll\) a). The lower triangular portion is filled with a dielectric of dielectric constant K, as shown in the figure. Capacitance of this capacitor is :",
    img(10, 5, (500, 1060, 730, 1230), "two horizontal parallel plates of length a separated by distance d; the dielectric K fills the lower triangular wedge, which is thick (full height d) at the right end and tapers to nothing at the left end")),
  opts(r"\(\frac{K\varepsilon_0 a^2}{2d(K + 1)}\)", r"\(\frac{K\varepsilon_0 a^2}{d(K - 1)}\ln K\)",
       r"\(\frac{K\varepsilon_0 a^2}{d}\ln K\)", r"\(\frac{1}{2}\frac{K\varepsilon_0 a^2}{d}\)"),
  ["B"],
  p(img(10, 6, (180, 110, 420, 300), "the capacitor split into thin vertical strips of width dx; in each strip C1 is the air part above and C2 is the dielectric part of height y below, with y measured from the lower plate"),
    r"\(\frac{y}{x} = \frac{d}{a}\)",
    r"\(\Rightarrow y = \frac{d}{a}x\)",
    r"\(C_1 = \frac{\varepsilon_0 a\,dx}{d - y}\) ; \(C_2 = \frac{K\varepsilon_0 a\,dx}{y}\)",
    r"\(C_{eq} = \frac{C_1 C_2}{C_1 + C_2} = \frac{K\varepsilon_0 a\,dx}{Kd + (1 - K)y}\)",
    r"\(\int_0^a \frac{K\varepsilon_0 a\,dx}{Kd + (1 - K)\frac{d}{a}x} = \frac{K\varepsilon_0 a^2 \ln K}{d(K - 1)}\)"))

at(6)

q(11, "Dual Nature of Radiation and Matter",
  p(r"Surface of certain metal is first illuminated with light of wavelength \(\lambda_1 = 350\) nm and then, by light of wavelength \(\lambda_2 = 540\) nm. It is found that the maximum speed of the photo electrons in the two cases differ by a factor of 2. The work function of the metal (in eV) is close to : (Energy of photon \(= \frac{1240}{\lambda\,(\text{in nm})}\) eV)"),
  opts("5.6", "2.5", "1.8", "1.4"),
  ["C"],
  p(r"\(\frac{V_1}{V_2} = \frac{2}{1}\)",
    r"\(\frac{k_1}{k_2} = \frac{4}{1}\)",
    r"\(k_1 = \frac{1240}{350} - W = 3.54 - W\)",
    r"\(k_2 = \frac{1240}{540} - W = 2.3 - W\)",
    r"\(\frac{k_1}{k_2} = \frac{3.54 - W}{2.3 - W} = \frac{4}{1}\)",
    r"\(3.54 - W = 9.2 - 4W\)",
    r"\(3W = 5.66\)",
    r"\(W \simeq 1.8\) eV",
    "Option (3)"))

at(7)

q(12, "Moving Charges and Magnetism",
  p(r"An infinitely long current carrying wire and a small current carrying loop are in the plane of the paper as shown. The radius of the loop is a and distance of its centre from the wire is d (d \(\gg\) a). If the loop applies a force F on the wire then :",
    img(12, 7, (500, 200, 730, 395), "a long vertical wire carrying current upward, and a small circular loop of radius a to its right whose centre is at distance d from the wire, marked by a dashed horizontal line and an arrow labelled d")),
  opts(r"\(F \propto \left(\frac{a^2}{d^3}\right)\)", r"\(F \propto \left(\frac{a}{d}\right)\)", r"\(F = 0\)", r"\(F \propto \left(\frac{a}{d}\right)^2\)"),
  ["D"],
  p(r"work done by magnetic force \(= f\,dx\)",
    r"\(f\,dx = -dU\)",
    r"\(f = -\frac{dU}{dx}\)",
    r"\(U = -\vec{M} \cdot \vec{B}\)",
    r"\(U = -\frac{I_2 \times \pi a^2 \times \mu_0 I_1}{2\pi x}\cos 0^\circ\)",
    r"\(\frac{dU}{dx} = \frac{\mu_0 I_1 I_2 \pi a^2}{2\pi}\left(\frac{1}{x^2}\right)\)",
    r"\(f = \frac{\mu_0 I_1 I_2 \pi a^2}{2\pi d^2}\) (put \(x = d\))",
    r"\(f \propto \frac{a^2}{d^2}\)"))

q(13, "Waves",
  p(r"A heavy ball of mass M is suspended from the ceiling of a car by a light string of mass m (m\(\ll\)M). When the car is at rest, the speed of transverse waves in the string is 60 ms\(^{-1}\). When the car has acceleration a, the wave-speed increases to 60.5 ms\(^{-1}\). The value of a, in terms of gravitational acceleration g, is closest to :"),
  opts(r"\(\frac{g}{20}\)", r"\(\frac{g}{5}\)", r"\(\frac{g}{10}\)", r"\(\frac{g}{30}\)"),
  ["B"],
  p(r"\(V = \sqrt{\frac{Mg}{\mu}}\)",
    r"\(\frac{\Delta V}{V} = \frac{1}{2}\frac{\Delta g}{g}\)",
    r"\(\frac{0.5}{60} = \frac{1}{2}\frac{\left(\sqrt{a^2 + g^2} - g\right)}{g}\)",
    r"\(\frac{1}{60} = 1 + \frac{1}{2}\frac{a^2}{g^2} - 1\)",
    r"\(\frac{1}{60} = \frac{a^2}{2g^2}\)",
    r"\(\Rightarrow a^2 = \frac{g^2}{30}\)",
    r"\(\Rightarrow a = \frac{g}{\sqrt{30}} \simeq \frac{g}{5}\)"))

at(8)

q(14, "Current Electricity",
  p("When the switch S, in circuit shown, is closed, then the value of current i will be :",
    img(14, 8, (420, 748, 810, 965), "a node C joined to three branches: to the left a 2 ohm resistor to a 20 V terminal A with current i1, to the right a 4 ohm resistor to a 10 V terminal B with current i2, and downward a 2 ohm resistor in series with switch S to earth (V = 0), carrying current i")),
  opts("4 A", "5 A", "3 A", "2 A"),
  ["B"],
  p(r"\(\frac{V - 20}{2} + \frac{V}{2} + \frac{V - 10}{4} = 0\)",
    r"\(2V - 40 + 2V + V - 10 = 0\)",
    r"\(5V = 50\)",
    r"\(V = 10\) V",
    r"\(I = \frac{V}{2} = 5\) A"))

at(9)

q(15, "Moving Charges and Magnetism",
  p("A current loop, having two circular arcs joined by two radial lines is shown in the figure. It carries a current of 10 A. The magnetic field at point O will be close to :",
    img(15, 9, (500, 172, 730, 422), "two radial lines from point O making an angle of 45 degrees; along them points Q and R are 3 cm from O and points P and S are a further 2 cm out; arcs QR and PS join the lines, and the current i = 10 A runs Q to R along the inner arc, R to S, S to P along the outer arc, and P to Q")),
  opts(r"\(1.5 \times 10^{-5}\) T", r"\(1.0 \times 10^{-5}\) T", r"\(1.5 \times 10^{-7}\) T", r"\(1.0 \times 10^{-7}\) T"),
  ["B"],
  p(r"B due to wire QR :-",
    r"\(\mu_0\,\frac{1}{8} \times \frac{10}{2 \times (3\ \text{cm})}\)",
    "B due to wire PS :-",
    r"\(\mu_0\left(\frac{1}{8}\right) \times \frac{10}{2\,(5\ \text{cm})}\)",
    r"\(B_{net} = \frac{\mu_0}{8}\,\frac{10}{2}\left(\frac{1}{3 \times 10^{-2}} - \frac{1}{5 \times 10^{-2}}\right)\)",
    r"\(= \frac{4\pi \times 10^{-7} \times 10}{16 \times 10^{-2}} \times \frac{2}{15}\) T",
    r"\(= \frac{\pi \times 10^{-4}}{30}\) T",
    r"\(= \frac{3.14}{30} \times 10^{-4}\) T",
    r"\(\simeq 10^{-5}\) T",
    "Option (2) is correct."))

at(10)

q(16, "Current Electricity",
  p(r"Mobility of electrons in a semiconductor is defined as the ratio of their drift velocity to the applied electric field. If, for an n-type semiconductor, the density of electrons is \(10^{19}\) m\(^{-3}\) and their mobility is 1.6 m\(^2\)/(V.s) then the resistivity of the semiconductor (since it is an n-type semiconductor contribution of holes is ignored) is close to :"),
  opts(r"\(0.4\ \Omega\text{m}\)", r"\(2\ \Omega\text{m}\)", r"\(4\ \Omega\text{m}\)", r"\(0.2\ \Omega\text{m}\)"),
  ["A"],
  p(r"\(\mu = \frac{V_d}{E}\)",
    r"\(I = n e A V_d\)",
    r"\(\Rightarrow \mu = \frac{I}{neAE}\)",
    r"\(\mu = \frac{I \cdot \ell}{neA(E\ell)} = \frac{I\ell}{neAV}\)",
    r"\(\mu = \frac{I\ell}{neA\,I \cdot R}\)",
    r"\(\mu = \frac{\ell A}{neA\rho\ell} = \frac{1}{ne\rho}\)",
    r"\(\Rightarrow \rho = \frac{1}{ne\mu} = \frac{1}{10^{19} \times 1.6 \times 10^{-19} \times 1.6}\)",
    r"\(\rho = \frac{1}{1.6 \times 1.6} \simeq 0.4\ \Omega\text{m}\)"))

q(17, "Wave Optics",
  p(r"Consider a tank made of glass (refractive index 1.5) with a thick bottom. It is filled with a liquid of refractive index \(\mu\). A student finds that, irrespective of what the incident angle i (see figure) is for a beam of light entering the liquid, the light reflected from the liquid glass interface is never completely polarized. For this to happen, the minimum value of \(\mu\) is :",
    img(17, 10, (490, 845, 740, 1045), "a glass tank with a thick bottom of refractive index n = 1.5, filled with a liquid; a light ray enters the liquid at angle of incidence i to the vertical, refracts down to the liquid-glass interface and is partly reflected back up")),
  opts(r"\(\sqrt{\frac{5}{3}}\)", r"\(\frac{4}{3}\)", r"\(\frac{5}{\sqrt{3}}\)", r"\(\frac{3}{\sqrt{5}}\)"),
  ["D"],
  p(r"\(\tan\theta = \frac{1.5}{\mu}\) ; \(\sin\theta = \frac{1}{\mu}\)",
    r"\(\frac{1}{\sqrt{\mu^2 - 1}} = \frac{3}{2\mu}\)",
    r"\(4\mu^2 = 9(\mu^2 - 1)\)",
    r"\(5\mu^2 = 9\)",
    r"\(\mu = \frac{3}{\sqrt{5}}\)"))

at(11)

q(18, "Gravitation",
  p("If the angular momentum of a planet of mass m, moving around the Sun in a circular orbit is L, about the center of the Sun, its areal velocity is :"),
  opts(r"\(\frac{L}{m}\)", r"\(\frac{L}{2m}\)", r"\(\frac{4L}{m}\)", r"\(\frac{2L}{m}\)"),
  ["B"],
  p(r"\(\frac{dA}{dt} = \frac{L}{2m}\)", "Option (2)"))

q(19, "Laws of Motion",
  p("A block of mass 10 kg is kept on a rough inclined plane as shown in the figure. A force of 3 N is applied on the block. The coefficient of static friction between the plane and the block is 0.6. What should be the minimum value of force P, such that the block doesnot move downward?",
    img(19, 11, (495, 500, 730, 670), "a 10 kg block on an incline of 45 degrees to the horizontal; a force P acts up along the incline and a force of 3 N acts down along the incline")),
  opts("32 N", "25 N", "23 N", "18 N"),
  ["A"],
  p(r"\(P + f_r = 3 + mg\sin 45^\circ\)",
    r"\(P = 3 + \frac{100}{\sqrt{2}} - 0.6\,\frac{100}{\sqrt{2}}\)",
    r"\(P = 3 + \frac{40}{\sqrt{2}}\)",
    r"\(\simeq 32\) N",
    "Option (1) is correct."))

q(20, "Mechanical Properties of Solids",
  p(r"A rod, of length L at room temperature and uniform area of cross section A, is made of a metal having coefficient of linear expansion \(\alpha/^\circ\)C. It is observed that an external compressive force F, is applied on each of its ends, prevents any change in the length of the rod, when its temperature rises by \(\Delta T\) K. Young's modulus, Y, for this metal is :"),
  opts(r"\(\frac{F}{A\alpha\Delta T}\)", r"\(\frac{F}{2A\alpha\Delta T}\)", r"\(\frac{2F}{A\alpha\Delta T}\)", r"\(\frac{F}{A\alpha(\Delta T - 273)}\)"),
  ["A"],
  p(r"\(\frac{F}{A} = Y\frac{\Delta L}{L}\)",
    r"\(\frac{F}{A} = Y\alpha\Delta T\)",
    r"\(Y = \frac{F}{A\alpha\Delta T}\)"))

at(12)

q(21, "Motion in a Plane",
  p(r"A particle is moving with a velocity \(\vec{v} = K(y\,\hat{i} + x\,\hat{j})\), where K is a constant. The general equation for its path is :"),
  opts(r"\(y = x^2 + \text{constant}\)", r"\(y^2 = x^2 + \text{constant}\)", r"\(y^2 = x + \text{constant}\)", r"\(xy = \text{constant}\)"),
  ["B"],
  p(r"\(\frac{dx}{dt} = y\)",
    r"\(\frac{dy}{dt} = x\)",
    r"\(\frac{dx}{dy} = \frac{y}{x}\)",
    r"\(x\,dx = y\,dy\)",
    r"\(y^2 = x^2 + C\)"))

q(22, "Electromagnetic Induction",
  p(r"A conducting circular loop made of a thin wire, has area \(3.5 \times 10^{-3}\) m\(^2\) and resistance \(10\ \Omega\). It is placed perpendicular to a time dependent magnetic field \(B(t) = (0.4\,\text{T})\sin(50\pi t)\). The field is uniform in space. Then the net charge flowing through the loop during t = 0 s and t = 10 ms is close to :"),
  opts("6 mC", "14 mC", "7 mC", "21 mC"),
  ["A", "B", "C", "D"],
  p(r"\(\Delta q = \frac{\Delta\phi}{R}\)",
    r"\(B = 0.4\sin 50\pi t\)",
    r"\(\phi = B \cdot A = (0.4\sin 50\pi t)\,3.5 \times 10^{-3}\)",
    r"\(= 1.4 \times 10^{-3}\sin 50\pi t\)",
    r"At \(t = 0\) ; \(\phi = 0\)",
    r"At \(t = 10 \times 10^{-3}\) s",
    r"\(\phi = 1.4 \times 10^{-3}\sin(50\pi \cdot 10^{-2})\)",
    r"\(= 1.4 \times 10^{-3}\)",
    r"\(\Rightarrow \Delta q = \frac{1.4 \times 10^{-3}}{10} = 0.14 \times 10^{-3}\)",
    r"\(= 0.14\) mC."),
  status="BONUS",
  key="Career Point answer key (Bonus: the source's own solution gets 0.14 mC, which is not among the options)",
  note="The source marks the answer as Bonus; its solution gets 0.14 mC, which matches none of the options. Recorded as BONUS with all four options accepted. The question prints the end time as \"t = 0 ms\"; the solution uses 10 ms, so it is typed as 10 ms.")

at(13)

q(23, "System of Particles and Rotational Motion",
  p(r"An L-shaped object, made of thin rods of uniform mass density, is suspended with a string as shown in figure. If AB = BC, and the angle made by AB with downward vertical is \(\theta\), then :",
    img(23, 13, (470, 175, 780, 475), "an L-shaped object ABC with a right angle (90 degrees) at B, hung by a string from the ceiling at end A; the rod AB makes angle theta with the downward vertical through A, B is to the left and C hangs down to the right; a z (up) and x (right) axis pair is drawn beside it")),
  opts(r"\(\tan\theta = \frac{1}{3}\)", r"\(\tan\theta = \frac{1}{2}\)", r"\(\tan\theta = \frac{2}{\sqrt{3}}\)", r"\(\tan\theta = \frac{1}{2\sqrt{3}}\)"),
  ["A"],
  p(img(23, 13, (180, 605, 350, 830), "the L-shaped object with the vertical through the suspension point; the weight mg of each rod acts at its midpoint, at horizontal distances d1 and d2 from the vertical line, with angle theta marked"),
    r"\(mg\,\frac{a}{2}\,d_1 = mg\,d_2\)",
    r"\(mg\,\frac{a}{2}\sin\theta = mg\left(\frac{a}{2}\cos\theta - a\sin\theta\right)\)",
    r"\(\frac{\sin\theta}{2} = \frac{\cos\theta}{2} - \sin\theta\)",
    r"\(\frac{3}{2}\sin\theta = \frac{\cos\theta}{2}\)",
    r"\(\tan\theta = \frac{1}{3}\)"))

q(24, "Current Electricity",
  p("A copper wire is stretched to make it 0.5% longer. The percentage change in its electrical resistance if its volume remains unchanged is :"),
  opts("0.5 %", "2.5 %", "2.0 %", "1.0 %"),
  ["D"],
  p(r"\(R = \rho\,\frac{\ell}{A}\)",
    r"\(A\ell = \text{constant}\)",
    r"\(\frac{\Delta A}{A} + \frac{\Delta\ell}{\ell} = 0\)",
    r"\(100 \times \frac{\Delta\ell}{\ell} = 0.5\,\%\)",
    r"\(\frac{\Delta A}{A} \times 100 = -0.5\%\)",
    r"\(\Rightarrow \frac{\Delta R}{R} = \frac{\Delta\ell}{\ell} - \frac{\Delta A}{A}\)",
    r"So, \(\frac{\Delta R}{R} \times 100 = 0.5 - (-0.5) = 1\ \%\)",
    "option (4)"))

at(14)

q(25, "Electric Charges and Fields",
  p(r"Three charges +Q, q, +Q are placed respectively, at distance, 0, d/2 and d from the origin, on the x-axis. If the net force experienced by +Q, placed at x = 0, is zero, then value of q is :"),
  opts(r"+Q/2", r"\(-\)Q/4", r"+Q/4", r"\(-\)Q/2"),
  ["B"],
  p(r"\(\frac{kQq}{\left(\frac{d}{2}\right)^2} = \frac{kQ^2}{d^2}\)",
    r"\(q = \frac{Q}{4}\frac{d^2}{d^2}\)",
    r"\(q = -\frac{Q}{4}\)",
    "Option (2) is correct."))

q(26, "Magnetism and Matter",
  p("A bar magnet is demagnetized by inserting it inside a solenoid of length 0.2 m, 100 turns, and carrying a current of 5.2 A. The coercivity of the bar magnet is :"),
  opts("2600 A/m", "1200 A/m", "520 A/m", "285 A/m"),
  ["A"],
  p(r"\(B = \mu_0 n i\)",
    r"\(= \mu_0\,\frac{100}{0.2} \times 5.2 = \mu_0 H\)",
    r"\(H = 2600\) A/m",
    "Option (1) is correct."))

at(15)

q(27, "Current Electricity",
  p(r"A resistance is shown in the figure. Its value and tolerance are given respectively by :",
    img(27, 15, (355, 335, 870, 505), "a cylindrical resistor with four colour bands marked by arrows: the bands read red, violet, orange and silver from the left end")),
  opts(r"\(270\ \Omega\), 10 %", r"\(270\ \Omega\), 5 %", r"\(27\ \text{k}\Omega\), 10 %", r"\(27\ \text{k}\Omega\), 20 %"),
  ["C"],
  p("From colour code table",
    r"\(R = 27 \times 10^3 \pm 10\%\)",
    r"\(R = 27\ \text{k}\Omega \pm 10\%\)"))

q(28, "Work, Energy and Power",
  p("A block of mass m, lying on a smooth horizontal surface, is attached to a spring (of negligible mass) of spring constant k. The other end of the spring is fixed, as shown in the figure. The block is initally at rest in its equilibrium position. If now the block is pulled with a constant force F, the maximum speed of the block is",
    img(28, 15, (470, 825, 750, 935), "a block of mass m on a smooth horizontal surface, joined to a wall on the left by a spring, with a constant force F pulling the block to the right")),
  opts(r"\(\frac{2F}{\sqrt{mk}}\)", r"\(\frac{\pi F}{\sqrt{mk}}\)", r"\(\frac{F}{\pi\sqrt{mk}}\)", r"\(\frac{F}{\sqrt{mk}}\)"),
  ["D"],
  p(r"For maximum speed \(F = kx\)",
    r"\(x = \frac{F}{k}\)",
    r"\(Fx = \frac{1}{2}kx^2 + \frac{1}{2}mV^2\)",
    r"\(\frac{F^2}{k} = \frac{1}{2}\frac{kF^2}{k^2} + \frac{1}{2}mV^2\)",
    r"\(\frac{F^2}{2k} = \frac{mV^2}{2}\)",
    r"\(V = \frac{F}{\sqrt{mk}}\)"))

at(16)

q(29, "Oscillations",
  p(r"Two masses m and \(\frac{m}{2}\) are connected at the two ends of a massless rigid rod of length \(\ell\). The rod is suspended by a thin wire of torsional constant k at the centre of mass of the rod-mass system (see figure). Because of torsional constant k, the restoring torque is \(\tau = k\theta\) for angular displacement \(\theta\). If the rod is rotated by \(\theta_0\) and released, the tension in it when it passes through its mean position will be :",
    img(29, 16, (490, 426, 730, 680), "a horizontal rod of length l hung at its middle by a thin vertical wire from the ceiling; a mass m/2 sits at the left end and a mass m at the right end")),
  opts(r"\(\frac{2k\theta_0^2}{\ell}\)", r"\(\frac{k\theta_0^2}{\ell}\)", r"\(\frac{3k\theta_0^2}{\ell}\)", r"\(\frac{k\theta_0^2}{2\ell}\)"),
  ["B"],
  p(img(29, 16, (185, 770, 440, 985), "the rod suspended at its centre of mass: the mass m is at distance l/3 on one side and the mass m/2 at distance 2l/3 on the other side"),
    r"\(\frac{1}{2}k\theta_0^2 = \frac{1}{2}I\omega^2\)",
    r"\(\frac{1}{2}k\theta_0^2 = \frac{1}{2}\left(\frac{m\ell^2}{9} + \frac{m}{2}\frac{4\ell^2}{9}\right)\omega^2\)",
    r"\(\omega^2 = \frac{3k\theta_0^2}{m\ell^2}\)",
    r"\(T = m\omega^2\,\frac{\ell}{3} = m\,\frac{3k\theta_0^2}{m\ell^2} \cdot \frac{\ell}{3} = \frac{k\theta_0^2}{\ell}\)",
    "Option (2) is correct."))

at(17)

q(30, "Work, Energy and Power",
  p(r"Three blocks A, B and C are lying on a smooth horizontal surface, as shown in the figure. A and B have equal masses, m while C has mass M. Block A is given an initial speed v towards B due to which it collides with B perfectly inelastically \(\frac{5}{6}\)th of the initial kinetic energy is lost in whole process. What is value of M/m?",
    img(30, 17, (455, 240, 770, 308), "three blocks in a row on a smooth horizontal surface: A of mass m, B of mass m and C of mass M")),
  opts("2", "3", "5", "4"),
  ["D"],
  p(r"\(\frac{P^2}{2m} - \frac{P^2}{2(2m + M)} = \frac{5}{6}\frac{P^2}{2m}\)",
    r"\(\frac{1}{m} - \frac{1}{(2m + M)} = \frac{5}{6m}\)",
    r"\(\frac{2m + M - m}{m(2m + M)} = \frac{5}{6m}\)",
    r"\(6(m + M) = 5(2m + M)\)",
    r"\(6m + 6M = 10m + 5M\)",
    r"\(4m = M\)",
    r"\(\frac{m}{M} = \frac{1}{4}\)",
    r"\(\Rightarrow \frac{M}{m} = 4\)",
    "Option (4) is correct."))

paper.save()
