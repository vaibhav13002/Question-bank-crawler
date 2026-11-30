"""12 Apr 2019 Shift 1, Physics (Q1-Q30), from Career Point's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2019-04-12-s1-phy")
q, img, at = paper.q, paper.img, paper.at

at(1)

q(1, "Motion in a Plane",
  p(r"A shell is fired from a fixed artillery gun with an initial speed u such that it hits the target on the ground at a distance R from it. If \(t_1\) and \(t_2\) are the values of the time taken by it to hit the target in two possible ways, the product \(t_1t_2\) is -"),
  opts(r"\(2R/g\)", r"\(R/2g\)", r"\(R/g\)", r"\(R/4g\)"),
  ["A"],
  p(img(1, 1, (180, 625, 385, 715), "two trajectories from the same point to the same target at range R, a flatter one with time of flight t1 at angle theta and a higher one with time of flight t2 at angle 90 minus theta"),
    r"For \(\theta\) &amp; \(90 - \theta\) angle of projection, range will be same",
    r"Time of flight for \(\theta\) : \(t_1 = \frac{2u\sin\theta}{g}\)",
    r"Time of flight for \(90 - \theta\) : \(t_2 = \frac{2u\sin(90 - \theta)}{g} = \frac{2u\cos\theta}{g}\)",
    r"\(\Rightarrow t_1t_2 = \frac{4u^2\sin\theta\cos\theta}{g^2} = \frac{2u^2}{g}\left(\frac{\sin 2\theta}{g}\right) = \frac{2}{g}\left(\frac{u^2\sin 2\theta}{g}\right) = \frac{2R}{g}\)"))

q(2, "System of Particles and Rotational Motion",
  p(r"A circular disc of radius b has a hole of radius a at its centre (see figure). If the mass per unit area of the disc varies as \(\left(\frac{\sigma_0}{r}\right)\), then the radius of gyration of the disc about its axis passing through the centre is:",
    img(2, 1, (535, 1105, 690, 1255), "a circular disc of outer radius b with a concentric circular hole of radius a, the annular region hatched")),
  opts(r"\(\frac{a + b}{3}\)", r"\(\sqrt{\frac{a^2 + b^2 + ab}{3}}\)", r"\(\sqrt{\frac{a^2 + b^2 + ab}{2}}\)", r"\(\frac{a + b}{2}\)"),
  ["B"],
  p(img(2, 2, (180, 128, 349, 267), "the annular disc with a thin ring of radius r and width dr marked, between inner radius a and outer radius b"),
    r"\(dm = \left(\frac{\sigma_0}{r}\right)(2\pi r\,dr) = 2\pi\sigma_0\,dr\)",
    r"\(I = mk^2\) : \(k\) = radius of gyration",
    r"\(\int_a^b (dm)r^2 = k^2\int_a^b dm\)",
    r"\(\Rightarrow \int_a^b (2\pi\sigma_0\,dr)r^2 = k^2\int_a^b 2\pi\sigma_0\,dr\)",
    r"\(\Rightarrow 2\pi\sigma_0\left[\frac{b^3 - a^3}{3}\right] = k^2\,2\pi\sigma_0(b - a)\)",
    r"\(\Rightarrow \frac{(b - a)(b^2 + a^2 + ab)}{3} = k^2(b - a)\)",
    r"\(k = \sqrt{\frac{a^2 + b^2 + ab}{3}}\)"))

at(2)

q(3, "Electric Charges and Fields",
  p(r"Shown in the figure is a shell made of a conductor. It has inner radius a and outer radius b, and carries charge Q. At its centre is a dipole \(\vec{p}\) as shown. In this case;",
    img(3, 2, (540, 748, 685, 890), "a conducting spherical shell with a cavity, a dipole p pointing upward at the centre of the cavity")),
  opts(r"surface charge density on the inner surface is uniform and equal to \(\frac{(Q/2)}{4\pi a^2}\)",
       r"surface charge density on the outer surface depends on \(|\vec{p}|\)",
       "surface charge density on the inner surface of the shell is zero everywhere",
       "electric field outside the shell is the same as that of a point charge at the centre of the shell"),
  ["D"],
  p("The charge distribution at equilibrium on the conductor will be like :",
    img(3, 2, (530, 1115, 690, 1290), "the conducting shell in equilibrium: negative charges on the inner surface near the head of the dipole, positive charges on the inner surface near its tail, and uniformly spread positive charges on the outer surface"),
    "Net charge on the outer surface = Q",
    "Total charge on the inner surface = 0",
    "So for any observer outside the shell, the resultant electric field is due to Q uniformly distributed on the outer surface only."))

at(3)

q(4, "Moving Charges and Magnetism",
  p(r"A thin ring of 10 cm radius carries a uniformly distributed charge. The ring rotates at a constant angular speed of \(40\ \pi\ \text{rad s}^{-1}\) about its axis, perpendicular to its plane. If the magnetic field at its centre is \(3.8 \times 10^{-9}\) T, then the charge carried by the ring is close to \((\mu_0 = 4\pi \times 10^{-7}\ \text{N/A}^2)\)."),
  opts(r"\(7 \times 10^{-6}\ \text{C}\)", r"\(4 \times 10^{-5}\ \text{C}\)", r"\(2 \times 10^{-6}\ \text{C}\)", r"\(3 \times 10^{-5}\ \text{C}\)"),
  ["D"],
  p(img(4, 3, (180, 335, 430, 475), "a positively charged ring of radius R centred at O rotating with angular speed omega; Q marks the charge on the ring"),
    r"\(R = 10\ \text{cm} = 10^{-1}\ \text{m}\)",
    r"\(\omega = 40\pi\ \text{rad/s}\)",
    r"\(B_0 = 3.8 \times 10^{-9}\ \text{T}\)",
    r"\(I = \frac{\Delta Q}{\Delta t} = \frac{Q}{\left[\frac{2\pi}{\omega}\right]}\)",
    r"\(B_0 = \frac{\mu_0 I}{2R} = \frac{\mu_0\left[\frac{Q}{\left(\frac{2\pi}{\omega}\right)}\right]}{2R}\)",
    r"\(\Rightarrow B_0 = \frac{\mu_0 Q\omega}{4\pi R}\)",
    r"\(\Rightarrow Q = \frac{B_0\,4\pi R}{\mu_0\omega}\)",
    r"\(= \frac{(3.8 \times 10^{-9})(4\pi \times 10^{-1})}{(4\pi \times 10^{-7})(40\pi)}\)",
    r"\(= \frac{380 \times 10^{-2} \times 10^{-9} \times 10^{-1}}{40 \times 3.14 \times 10^{-7}}\)",
    r"\(= \frac{380}{125.6} \times 10^{-12+7} = 3 \times 10^{-5}\ \text{C}\)"))

q(5, "Laws of Motion",
  p(r"A uniform rod of length \(\ell\) is being rotated in a horizontal plane with a constant angular speed about an axis passing through one of its ends. If the tension generated in the rod due to rotation is T(x) at a distance x from the axis, then which of the following graphs depicts it most closely?"),
  opts(img(5, 3, (215, 1245, 380, 1365), "graph of T(x) against x: a horizontal line at constant height from x = 0 to x = l, then dropping vertically to the axis"),
       img(5, 3, (433, 1245, 595, 1365), "graph of T(x) against x: a straight line falling from the maximum at x = 0 down to zero at x = l"),
       img(5, 3, (647, 1245, 810, 1365), "graph of T(x) against x: a curve rising from zero at x = 0, concave down, to a maximum at x = l, then dropping vertically to the axis"),
       img(5, 3, (866, 1245, 1030, 1365), "graph of T(x) against x: a curve starting at the maximum at x = 0, concave down, falling to zero at x = l")),
  ["D"],
  p(img(5, 4, (185, 135, 365, 310), "a rod of mass m and length l rotating about a vertical axis at its left end, with tension T(x) at distance x and a small element dm of length dL at distance L from the axis"),
    r"\(T(x) = \int_x^{\ell} (dm)\omega^2 L\)",
    r"\(= \int_x^{\ell}\left[\frac{m}{\ell}dL\right]\omega^2 L\)",
    r"\(= \frac{m}{\ell}\omega^2\left[\frac{L^2}{2}\right]_x^{\ell}\)",
    r"\(T(x) = \frac{m\omega^2}{2\ell}(\ell^2 - x^2)\)",
    r"\(T(x) = A - Bx^2\)",
    "(Parabola, mouth down)",
    img(5, 4, (185, 660, 345, 770), "graph of T(x) against x: a curve concave down, starting at the maximum on the T axis and falling to zero at x = l")))

at(4)

q(6, "Dual Nature of Radiation and Matter",
  p(r"The stopping potential \(V_0\) (in volt) as a function of frequency (\(\nu\)) for a sodium emitter, is shown in the figure. The work function of sodium, from the data plotted in the figure, will be: (Given: Planck's constant \((h) = 6.63 \times 10^{-34}\) Js, electron charges \(e = 1.6 \times 10^{-19}\) C)",
    img(6, 4, (520, 885, 700, 1040), "graph of stopping potential V0 (0 to 3.0 volt) against frequency (2 to 10, in units of 10^14 Hz) on a grid; a straight line rises from the frequency axis at 4 and passes through 1.0 volt at 6 and 2.0 volt at 8")),
  opts("1.95 eV", "2.12 eV", "1.82 eV", "1.66 eV"),
  ["D"],
  p(img(6, 4, (185, 1140, 510, 1310), "sketch of stopping potential V0 against frequency: a straight line rising from the threshold frequency on the frequency axis"),
    r"Work function \(= \phi_0 = h\nu_0\)",
    r"\(= \frac{(6.63 \times 10^{-34})(4 \times 10^{14})}{1.6 \times 10^{-19}}\ \text{eV} = 1.66\ \text{eV}\)"))

at(5)

q(7, "Electrostatic Potential and Capacitance",
  p(r"Two identical parallel plate capacitors, of capacitance C each, have plates of area A, separated by a distance d. The space between the plates of the two capacitors, is filled with three dielectrics, of equal thickness and dielectric constants \(K_1\), \(K_2\) and \(K_3\). The first capacitor is filled as shown in fig.I, and the second one is filled as shown in fig II.",
    r"If these two modified capacitors are charged by the same potential V, the ratio of the energy stored in the two, would be (\(E_1\) refers to capacitor (I) and \(E_2\) to capacitor (II)):",
    img(7, 5, (455, 305, 775, 430), "two parallel plate capacitors; in (I) three dielectric slabs K1, K2, K3 are stacked one above another parallel to the plates; in (II) the three dielectrics K1, K2, K3 stand side by side, each spanning the gap between the plates")),
  opts(r"\(\frac{E_1}{E_2} = \frac{(K_1 + K_2 + K_3)(K_2K_3 + K_3K_1 + K_1K_2)}{K_1K_2K_3}\)",
       r"\(\frac{E_1}{E_2} = \frac{K_1K_2K_3}{(K_1 + K_2 + K_3)(K_2K_3 + K_3K_1 + K_1K_2)}\)",
       r"\(\frac{E_1}{E_2} = \frac{(K_1 + K_2 + K_3)(K_2K_3 + K_3K_1 + K_1K_2)}{9K_1K_2K_3}\)",
       r"\(\frac{E_1}{E_2} = \frac{9K_1K_2K_3}{(K_1 + K_2 + K_3)(K_2K_3 + K_3K_1 + K_1K_2)}\)"),
  ["D"],
  p(img(7, 5, (180, 770, 540, 1195), "the two capacitors redrawn as circuits: (I) three capacitors K1, K2, K3 in series, (II) three capacitors K1, K2, K3 in parallel"),
    r"\(\frac{1}{C_1} = \frac{1}{k_1\left(\frac{\varepsilon_0 A}{d/3}\right)} + \frac{1}{k_2\left(\frac{\varepsilon_0 A}{d/3}\right)} + \frac{1}{k_3\left(\frac{\varepsilon_0 A}{d/3}\right)}\)",
    r"\(\frac{1}{C_1} = \frac{d}{3\varepsilon_0 A}\left[\frac{1}{k_1} + \frac{1}{k_2} + \frac{1}{k_3}\right]\)",
    r"\(C_1 = \frac{3\varepsilon_0 A}{d}\,\frac{k_1k_2k_3}{(k_1k_2 + k_2k_3 + k_3k_1)}\)",
    r"\(C_2 = k_1\frac{\varepsilon_0 A/3}{d} + k_2\frac{\varepsilon_0 A/3}{d} + k_3\frac{\varepsilon_0 A/3}{d} = \frac{\varepsilon_0 A}{3d}[k_1 + k_2 + k_3]\)",
    r"\(\frac{E_1}{E_2} = \frac{\frac{1}{2}C_1V^2}{\frac{1}{2}C_2V^2} = \frac{9k_1k_2k_3}{(k_1 + k_2 + k_3)(k_1k_2 + k_2k_3 + k_3k_1)}\)"))

at(6)

q(8, "Wave Optics",
  p(r"In a double slit experiment, when a thin film of thickness t having refractive index \(\mu\) is introduced in front of one of the slits, the maximum at the centre of the fringe pattern shifts by one fringe width. The value of t is (\(\lambda\) is the wavelength of the light used) :"),
  opts(r"\(\frac{\lambda}{2(\mu - 1)}\)", r"\(\frac{\lambda}{(2\mu - 1)}\)", r"\(\frac{2\lambda}{(\mu - 1)}\)", r"\(\frac{\lambda}{(\mu - 1)}\)"),
  ["D"],
  p("Normal YDSE without slab",
    img(8, 6, (190, 610, 580, 855), "double slit set-up without a slab: the first bright fringe on the screen has path difference equal to lambda and the central bright fringe has path difference zero"),
    img(8, 6, (183, 860, 530, 1105), "double slit set-up with a film of thickness t and index mu in front of slit S1; point P on the screen, formerly the first bright fringe, is now the central bright fringe, with S2P longer than S1P by lambda"),
    "For central bright at the position of first bright",
    r"\(\Rightarrow S_2P - S_1P = 0\)",
    r"\(\Rightarrow (\lambda + \ell) - (\ell - t + \mu t) = 0\)",
    "optical path length",
    r"\(\Rightarrow \lambda + \ell - \ell + t - \mu t = 0\)",
    r"\(\Rightarrow \lambda = t(\mu - 1)\)",
    r"\(\Rightarrow t = \frac{\lambda}{\mu - 1}\)"))

at(7)

q(9, "Ray Optics and Optical Instruments",
  p(r"The value of numerical aperature of the objective lens of a microscope is 1.25. If light of wavelength 5000 Å is used, the minimum separation between two points, to be seen as distinct, will be :"),
  opts(r"\(0.12\ \mu\text{m}\)", r"\(0.38\ \mu\text{m}\)", r"\(0.24\ \mu\text{m}\)", r"\(0.48\ \mu\text{m}\)"),
  ["C"],
  p("Numerical aperture of the microscope is given as",
    r"\(NA = \frac{0.61\lambda}{d}\)",
    "d = minimum separation between two points to be seen as distinct",
    r"\(\Rightarrow d = \frac{0.61\lambda}{NA} = \frac{(0.61)(5000 \times 10^{-10})}{1.25} = 2.4 \times 10^{-7}\ \text{m} = 0.24\ \mu\text{m}\)"),
  note="The solution's first formula is printed as NA = 0.61 lambda / d; the next line correctly uses d = 0.61 lambda / NA. The answer is unaffected.")

q(10, "Current Electricity",
  p(r"The resistive network shown below is connected to a D.C. source of 16 V. The power consumed by the network is 4 Watt. The value of R is:",
    img(10, 7, (440, 495, 785, 670), "a battery of emf 16 V in series with a resistance R, then a parallel pair of 4R and 4R, then R, then a parallel pair of 6R and 12R")),
  opts(r"\(16\ \Omega\)", r"\(1\ \Omega\)", r"\(8\ \Omega\)", r"\(6\ \Omega\)"),
  ["C"],
  p(img(10, 7, (185, 765, 1045, 935), "the network reduced in steps: the parallel pairs become 2R and 4R, giving a series chain 2R, R, 4R, R, which is a single resistance 8R across the 16 V source"),
    r"\(P = \frac{V^2}{R}\)",
    r"\(\Rightarrow 4 = \frac{16 \times 16}{8R}\)",
    r"\(\Rightarrow R = 8\ \Omega\)"))

q(11, "Motion in a Plane",
  p(r"The trajectory of a projectile near the surface of the earth is given as \(y = 2x - 9x^2\). If it were launched at an angle \(\theta_0\) with speed \(v_0\) then (\(g = 10\ \text{ms}^{-2}\)) :"),
  opts(r"\(\theta_0 = \cos^{-1}\left(\frac{1}{\sqrt{5}}\right)\) and \(v_0 = \frac{5}{3}\ \text{ms}^{-1}\)",
       r"\(\theta_0 = \cos^{-1}\left(\frac{2}{\sqrt{5}}\right)\) and \(v_0 = \frac{3}{5}\ \text{ms}^{-1}\)",
       r"\(\theta_0 = \sin^{-1}\left(\frac{2}{\sqrt{5}}\right)\) and \(v_0 = \frac{3}{5}\ \text{ms}^{-1}\)",
       r"\(\theta_0 = \sin^{-1}\left(\frac{1}{\sqrt{5}}\right)\) and \(v_0 = \frac{5}{3}\ \text{ms}^{-1}\)"),
  ["A"],
  p(r"\(y = x\tan\theta\left(1 - \frac{x}{R}\right)\) ....(i)",
    r"Given equation of trajectory : \(y = 2x - 9x^2 = 2x\left(1 - \frac{9x}{2}\right) = 2x\left(1 - \frac{x}{\left(\frac{2}{9}\right)}\right)\) .... (2)",
    "Comparing equation (1) &amp; (2)",
    r"\(\tan\theta = 2\) &amp; \(R = \frac{2}{9}\)",
    img(11, 8, (185, 370, 340, 520), "right triangle with perpendicular side 2, base 1 and hypotenuse root 5, angle theta at the base"),
    r"\(\cos\theta = \frac{1}{\sqrt{5}} \Rightarrow \theta = \cos^{-1}\left(\frac{1}{\sqrt{5}}\right)\)",
    r"\(\Rightarrow \frac{u^2\sin 2\theta}{g} = \frac{2}{9}\)",
    r"\(\Rightarrow \frac{u^2\left[\frac{2\tan\theta}{1 + \tan^2\theta}\right]}{10} = \frac{2}{9}\)",
    r"\(\Rightarrow u^2\left[\frac{4}{5}\right] = \frac{2}{9} \times 10\)",
    r"\(\Rightarrow u^2 = \frac{2 \times 10 \times 5}{9 \times 4}\)",
    r"\(\Rightarrow u = \frac{10}{6} = \frac{5}{3}\ \text{m/s}\)"))

at(8)

q(12, "Work, Energy and Power",
  p(r"A person of mass M is, sitting on a swing of length L and swinging with an angular amplitude \(\theta_0\). If the person stands up when the swing passes through its lowest point, the work done by him, assuming that his center of mass moves by a distance \(\ell\) (\(\ell \ll L\)), is close to;"),
  opts(r"\(mg\ell\,(1 + \theta_0^2)\)", r"\(mg\ell\)", r"\(mg\ell\left(1 + \frac{\theta_0^2}{2}\right)\)", r"\(mg\ell(1 - \theta_0^2)\)"),
  ["A"],
  p(img(12, 8, (180, 1180, 330, 1310), "a swing of length L displaced by angle theta0 from the vertical, with the person at the lowest point moving with maximum speed v_max"),
    "The force acting on the man at the lowest point",
    r"\(\Rightarrow F = mg + \frac{mv_{max}^2}{L}\)",
    r"\(= mg + \frac{m}{L}(V_{max})^2\)",
    r"\(= mg + \frac{m}{L}[A\omega]^2\)",
    r"\(\left[T = \frac{2\pi}{\omega} = 2\pi\sqrt{\frac{L}{g}} \Rightarrow \omega = \sqrt{\frac{g}{L}}\right]\)",
    r"\(= mg + \frac{m}{L}\left[(\theta_0 L)\left(\frac{\sqrt{g}}{L}\right)\right]^2\)",
    r"\(= mg + mg\theta_0^2\)",
    r"\(= mg(1 + \theta_0^2)\)",
    "Work done = (F) (displacement)",
    r"\(= [mg(1 + \theta_0^2)][\ell]\)",
    r"\(= mg\ell(1 + \theta_0^2)\)"))

at(9)

q(13, "Electric Charges and Fields",
  p(r"A point dipole \(\vec{p} = -p_0\hat{x}\) is kept at the origin. The potential and electric field due to this dipole on the y-axis at a distance d are, respectively: (Take V= 0 at infinity)"),
  opts(r"\(\frac{|\vec{p}|}{4\pi\epsilon_0 d^2}, \frac{-\vec{p}}{4\pi\epsilon_0 d^3}\)",
       r"\(0, \frac{-\vec{p}}{4\pi\epsilon_0 d^3}\)",
       r"\(\frac{|\vec{p}|}{4\pi\epsilon_0 d^2}, \frac{\vec{p}}{4\pi\epsilon_0 d^3}\)",
       r"\(0, \frac{\vec{p}}{4\pi\epsilon_0 d^3}\)"),
  ["B"],
  p(img(13, 9, (180, 965, 410, 1135), "x and y axes with a dipole p = -p0 x-hat at the origin O pointing in the negative x direction, and point A on the y axis at distance d, where the field E points in the positive x direction"),
    "A is an equatorial point w.r.t the dipole :",
    r"Electric field at A \(= \frac{-K\vec{p}}{r^3}\)",
    r"\(= -\left\{\frac{1}{4\pi\varepsilon_0}\frac{(-p_0\hat{x})}{d^3}\right\}\)",
    r"\(= \frac{p_0}{4\pi\varepsilon_0 d^3}\hat{x}\)",
    "Electric potential at A = 0"),
  key="Verified on review (Career Point key: option 2)",
  note="Options (2) and (4) are printed identically in the source; option (4) was restored to 0, p/(4 pi eps0 d^3), mirroring options (1) and (3), which differ only in the sign of the field. On the y-axis (the equatorial line) V = 0 and E = -p/(4 pi eps0 d^3), so option (2).")

at(10)

q(14, "Current Electricity",
  p(r"A galvanometer of resistance 100 \(\Omega\) has 50 divisions on its scale and has sensitivity of 20 \(\mu\)A/division. It is to be converted to a voltmeter with three ranges of 0-2V, 0-10 V and 0-20 V. The appropriate circuit to do so is"),
  opts(img(14, 10, (218, 200, 590, 308), "galvanometer G in series with R1, R2, R3 in a chain, with terminals taken from the junctions marked 2V, 10V, 20V; R1 = 1900 ohm, R2 = 8000 ohm, R3 = 10000 ohm"),
       img(14, 10, (650, 200, 1020, 308), "galvanometer G in series with R1, R2, R3 in a chain, with terminals taken from the junctions marked 20V, 10V, 2V; R1 = 19900 ohm, R2 = 9900 ohm, R3 = 1900 ohm"),
       img(14, 10, (218, 317, 590, 423), "galvanometer G in series with R1, R2, R3 in a chain, with terminals taken from the junctions marked 2V, 10V, 20V; R1 = 1900 ohm, R2 = 9900 ohm, R3 = 19900 ohm"),
       img(14, 10, (650, 317, 1020, 423), "galvanometer G in series with R1, R2, R3 in a chain, with terminals taken from the junctions marked 2V, 10V, 20V; R1 = 2000 ohm, R2 = 8000 ohm, R3 = 10000 ohm")),
  ["A"],
  p(r"sensitivity = 20 \(\mu\)A/div",
    "Total division = 50",
    r"\(\Rightarrow\) maximum current through galvanometer can be \(= I_{max} = (50)(20\ \mu A) = 10^{-3}\ A\)",
    r"\(R_G = 100\ \Omega\), with \(R_1\) in series across 0 V to 2 V",
    r"\(I_{max} = \frac{2}{100 + R_1} = 10^{-3}\)",
    r"\(\Rightarrow \frac{2}{10^{-3}} = 100 + R_1\)",
    r"\(\Rightarrow R_1 = 2000 - 100\)",
    r"\(\Rightarrow R_1 = 1900\ \Omega\)",
    r"With \(R_1 = 1900\) and \(R_2\) in series across 0 V to 10 V:",
    r"\(I_{max} = \frac{10}{R_G + R_1 + R_2}\)",
    r"\(\Rightarrow 10^{-3} = \frac{10}{100 + 1900 + R_2}\)",
    r"\(\Rightarrow R_2 + 2000 = \frac{10}{10^{-3}}\)",
    r"\(\Rightarrow R_2 = 10000 - 2000 = 8000\ \Omega\)",
    r"With \(R_1 = 1900\), \(R_2 = 8000\) and \(R_3\) in series across 0 V to 20 V:",
    r"\(I_{max} = \frac{20}{100 + 1900 + 8000 + R_3}\)",
    r"\(10000 + R_3 = 20000\)",
    r"\(R_3 = 10000\ \Omega\)"))

at(11)

q(15, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p("The truth table for the circuit given in the fig. is:",
    img(15, 11, (425, 159, 790, 250), "inputs A and B go to an OR gate; the output of the OR gate goes to one input of a NAND gate, and input A is also wired directly to the other input of the NAND gate; the NAND output is Y")),
  opts(img(15, 11, (216, 252, 330, 402), "truth table with columns A B Y and rows 0 0 1, 0 1 1, 1 0 1, 1 1 1"),
       img(15, 11, (433, 252, 545, 402), "truth table with columns A B Y and rows 0 0 1, 0 1 1, 1 0 0, 1 1 0"),
       img(15, 11, (651, 252, 762, 402), "truth table with columns A B Y and rows 0 0 0, 0 1 0, 1 0 1, 1 1 1"),
       img(15, 11, (866, 252, 978, 402), "truth table with columns A B Y and rows 0 0 1, 0 1 0, 1 0 0, 1 1 0")),
  ["B"],
  p(img(15, 11, (185, 460, 540, 570), "the same circuit with C marked at the OR gate output and D marked at the point where A is tapped off and fed to the NAND gate"),
    r"Effectively D = A &amp; C is output of 'OR' gate",
    "Y is output of 'NAND' gate",
    "A B C D Y: 0 0 0 0 1; 0 1 1 0 1; 1 0 1 1 0; 1 1 1 1 0"))

q(16, "Electromagnetic Induction",
  p(r"The figure shows a square loop L of side 5 cm which is connected to a network of resistances. The whole setup is moving towards right with a constant speed of 1 cm s<sup>-1</sup>. At some instant, a part of L is in a uniform magnetic field of 1 T, perpendicular to the plane of the loop. If the resistance of L is 1.7 \(\Omega\), the current in the loop at that instant will be close to :",
    img(16, 11, (400, 935, 830, 1125), "a square loop L of side 5 cm moving to the right at 1 cm per second, its left part inside a region of uniform magnetic field B pointing out of the page; the loop is connected to a bridge network between A, B, C and D with 1 ohm, 2 ohm, 1 ohm, 2 ohm arms and a 3 ohm resistor between B and D")),
  opts(r"\(115\ \mu\text{A}\)", r"\(150\ \mu\text{A}\)", r"\(170\ \mu\text{A}\)", r"\(60\ \mu\text{A}\)"),
  ["C"],
  p(img(16, 11, (185, 1240, 610, 1390), "the loop L with its left edge of length a in the magnetic field, moving with velocity v, connected to the bridge network A, B, C, D"),
    r"\(V = 1\ \text{cm/s} = 10^{-2}\ \text{m/s}\)",
    r"\(R_{loop} = 1.7\ \Omega\)",
    r"\(A = 5\ \text{cm} = 5 \times 10^{-2}\ \text{m}\)",
    r"equivalent circuit : \(R_{total} = R_{loop} + R_{wheatstone}\)",
    r"\(R_{eq} = \frac{(4)(2)}{4 + 2} = \frac{8}{6} = \frac{4}{3} = 1.3\ \Omega\)",
    r"\(R_{Total} = 1.7 + 1.3\)",
    r"\(\Rightarrow R_{Total} = 3\ \Omega\)",
    r"Induced emf \(= VB\ell\)",
    r"\(\Rightarrow\) current \(= I = \frac{(VB\ell)}{R_{Total}}\)",
    r"\(= \frac{(10^{-2})(1)(5 \times 10^{-2})}{3}\)",
    r"\(= \frac{5}{3} \times 10^{-4}\)",
    r"\(= 1.67 \times 10^{-4}\)",
    r"\(= 167 \times 10^{-6}\ \text{A}\)",
    r"\(\approx 170\ \mu\text{A}\)"))

at(12)

q(17, "Thermodynamics",
  p(r"A sample of an ideal gas is taken through the cyclic process abca as shown in the figure. The change in the internal energy of the gas along the path ca is \(-180\) J. The gas absorbs 250 J of heat along the path ab and 60 J along the path bc. The work done by the gas along the path abc is:",
    img(17, 12, (535, 800, 690, 940), "P-V diagram of the cycle abca: a to b is a horizontal line to the right at constant pressure, b to c a vertical line upward at constant volume, and c back to a along a curve")),
  opts("140 J", "130 J", "100 J", "120 J"),
  ["B"],
  p(img(17, 12, (185, 1035, 335, 1180), "the same P-V diagram of the cycle abca"),
    r"\(\Delta U_{ca} = -180\ \text{J}\)",
    r"\(\Delta U_{ac} = +180\ \text{J}\) (state function)",
    r"\(\Delta Q = \Delta U + \Delta W\)",
    r"\(\Delta Q_{a \to c} = \Delta U_{a \to c} + \Delta W_{a \to c}\)",
    r"\(\Delta Q_{a \to b} + \Delta Q_{b \to c} = 180 + \Delta W_{a \to c}\)",
    r"\(250 + 60 = 180 + \Delta W_{a \to c}\)",
    r"\(\Delta W_{a \to c} = 310 - 180 = 130\ \text{J}\)"))

at(13)

q(18, "Electromagnetic Waves",
  p(r"An electromagnetic wave is represented by the electric field \(\vec{E} = E_0\hat{n}\sin[\omega t + (6y - 8z)]\). Taking unit vectors in x, y and z directions to be \(\hat{i}, \hat{j}, \hat{k}\), the direction of propagation \(\hat{s}\), is :"),
  opts(r"\(\hat{s} = \frac{-4\hat{k} + 3\hat{j}}{5}\)", r"\(\hat{s} = \frac{4\hat{j} - 3\hat{k}}{5}\)",
       r"\(\hat{s} = \left(\frac{-3\hat{j} + 4\hat{k}}{5}\right)\)", r"\(\hat{s} = \frac{3\hat{i} - 4\hat{j}}{5}\)"),
  ["C"],
  p(r"\(\vec{E} = E_0\hat{n}[\omega t + (6y - 8z)]\)",
    r"\(\Rightarrow \vec{E} = E_0\hat{n}[\omega t - (8z - 6y)]\)",
    r"\(\Rightarrow \vec{E} = E_0\hat{n}\left[\omega t - \left(\frac{8}{10}\hat{k} - \frac{6}{10}\hat{j}\right).10\right]\)",
    r"\(\Rightarrow \vec{E} = E_0\hat{n}[\omega t - \hat{s}k]\)",
    r"\(\hat{s}\) = direction of propagation",
    r"\(\hat{s} = \left(\frac{8\hat{k} - 6\hat{j}}{10}\right)\)",
    r"\(= \left(\frac{4\hat{k} - 3\hat{j}}{5}\right)\)",
    r"\(= \frac{-3\hat{j} + 4\hat{k}}{5}\)"))

q(19, "Mechanical Properties of Solids",
  p(r"At \(40^\circ\) C, a brass wire of 1 mm radius is hung from the ceiling. A small mass, M is hung from the free end of the wire. When the wire is cooled down from \(40^\circ\)C to \(20^\circ\)C it regains its original length of 0.2 m. The value of M is close to :",
    r"(Coefficient of linear expansion and Young's modulus of brass are \(10^{-5}/^\circ\)C and \(10^{11}\ \text{N/m}^2\), respectively; \(g = 10\ \text{ms}^{-2}\))"),
  opts("1.5 kg", "0.5 kg", "9 kg", "0.9 kg"),
  ["C"],
  p(img(19, 13, (195, 1045, 270, 1170), "a wire of length L hung from a ceiling with a mass M at its free end"),
    r"\(r = 1\ \text{mm} = 10^{-3}\ \text{m}\)",
    r"\(L_0 = 0.2\ \text{m}\)",
    r"\(\Delta L = L_0 \times \Delta T\)",
    r"\(Y = \frac{(F/A)}{(\Delta L/L_0)}\)",
    r"\(\Rightarrow \frac{\Delta L}{L_0} = \frac{F}{AY}\)",
    r"\(\Rightarrow \Delta L = \frac{FL_0}{AY}\)",
    r"\(\Rightarrow L_0\alpha\Delta T = \frac{FL_0}{AY}\)",
    r"\(\Rightarrow \alpha\Delta T = \frac{Mg}{AY}\)",
    r"\(\Rightarrow M = \frac{\alpha\Delta T AY}{g}\)",
    r"\(= \frac{(10^{-5})(20)(\pi \times 10^{-6})(10^{11})}{(10)}\)",
    r"\(= 2\pi\ \text{kg}\)",
    r"\(= 2 \times 3.14\ \text{kg}\)",
    "= 6.28 kg (closest to 9)"),
  note="The source's own working gives 6.28 kg and says it is closest to 9 kg; none of the options is exactly 6.28 kg.")

at(14)

q(20, "Current Electricity",
  p(r"To verify Ohm's law, a student connects the voltmeter across the battery as, shown in the figure. The measured voltage is plotted as a function of the current, and the following graph is obtained;",
    img(20, 14, (470, 520, 740, 680), "circuit with a battery having internal resistance, an ammeter and a variable resistor in series with a resistor R, and a voltmeter connected across the battery"),
    img(20, 14, (495, 685, 720, 830), "graph of voltmeter reading V against current I: a straight line falling from 1.5 V on the V axis to a small value V0 near zero at I = 1000 mA"),
    r"If \(V_0\) is almost zero, identify the correct statement :"),
  opts(r"The value of the resistance R is 1.5 \(\Omega\)",
       r"The emf of the battery is 1.5 V and its internal resistance is 1.5 \(\Omega\)",
       r"The emf of the battery is 1.5 V and the value of R is 1.5 \(\Omega\)",
       "The potential difference across the battery is 1.5 V when it sends a current of 1000 mA"),
  ["B"],
  p(img(20, 14, (185, 1050, 450, 1195), "graph of voltmeter reading V against I: a straight line from 1.5 V at I = 0 down to zero at I = 1000 mA = 1 A"),
    img(20, 14, (185, 1195, 450, 1350), "circuit of a battery of emf E and internal resistance r, with a voltmeter across the battery, an ammeter, a variable resistor and a resistor R in series, current i"),
    "When voltmeter reading is zero",
    r"\(\Rightarrow E - ir = 0\)",
    r"\(\Rightarrow E - \left(\frac{E}{R + r}\right)r = 0\)",
    r"\(\Rightarrow 1 - \frac{r}{R + r} = 0\)",
    r"\(\Rightarrow R + r - r = 0\)",
    r"\(\Rightarrow R = 0\) : when voltmeter reading is zero",
    r"\(\Rightarrow R_{eq} = r\) (for circuit)",
    r"\(i = \frac{E}{r}\)",
    r"\(\Rightarrow 1000\ \text{mA} = \frac{1.5}{r}\) (E = 1.5V from graph)",
    r"\(\Rightarrow 1 = \frac{1.5}{r}\)",
    r"\(\Rightarrow r = 1.5\ \Omega\)"))

at(15)

q(21, "Ray Optics and Optical Instruments",
  p(r"A concave mirror has radius of curvature of 40 cm. It is at the bottom of a glass that has water filled up to 5 cm (see figure). If a small particle is floating on the surface of water, its image as seen, from directly above the glass, is at a distance d from the surface of water. The value of d is close to: (Refractive index of water = 1.33)",
    img(21, 15, (550, 650, 690, 805), "a glass of water with a concave mirror at its bottom; a particle floats on the water surface, 5 cm above the mirror")),
  opts("11.7 cm", "6.7 cm", "13.4 cm", "8.8 cm"),
  ["D"],
  p(img(21, 15, (188, 890, 600, 1170), "an observer above the glass looks down at the particle just inside the water surface; the water is 5 cm deep with refractive index 4/3; the mirror at the bottom has R = 40 cm, f = -20 cm, and a virtual image I forms below the mirror; H is the distance from the surface to the image"),
    r"\(\frac{1}{V} + \frac{1}{u} = \frac{1}{f}\)",
    r"\(\Rightarrow \frac{1}{V} + \frac{1}{(-5)} = \frac{1}{-20}\)",
    r"\(\Rightarrow \frac{1}{V} = \frac{1}{5} - \frac{1}{20}\)",
    r"\(\Rightarrow \frac{1}{V} = \frac{4 - 1}{20} = \frac{3}{20}\)",
    r"\(\Rightarrow V = \frac{20}{3}\ \text{cm}\)",
    r"\(H = 5 + \frac{20}{3} = \frac{35}{3}\ \text{cm}\)",
    r"\(H_{apparent} = \frac{H}{\mu} = \frac{\left(\frac{35}{3}\right)}{\left(\frac{4}{3}\right)} = \frac{35}{3} \times \frac{3}{4} = \frac{35}{4} = 8.8\ \text{cm}\)"))

at(16)

q(22, "Kinetic Theory",
  p("Two moles of helium gas is mixed with three moles of hydrogen molecules (taken to be rigid). What is the molar specific heat of mixture at constant volume ? (R = 8.3 J/mol K)"),
  opts("21.6 J/mol K", "19.7 J/mol K", "15.7 J/mol K", "17.4 J/mol K"),
  ["D"],
  p(r"\((C_V)_{mix} = \frac{n_1C_{V_1} + n_2C_{V_2}}{n_1 + n_2}\)",
    r"\(= \frac{(2)\left[\frac{fR}{2}\right]_{mono} + 3\left[\frac{fR}{2}\right]_{diatomic}}{2 + 3}\)",
    r"\(= \frac{2\left(\frac{3R}{2}\right) + 3\left(\frac{5R}{2}\right)}{5}\)",
    r"\(= \frac{21R}{10}\)",
    r"\(= \frac{21 \times 8.3}{10} = 17.4\ \text{J/mol-K}\)"))

q(23, "Magnetism and Matter",
  p(r"A magnetic compass needle oscillates 30 times per minute at a place where the dip is \(45^\circ\), and 40 times per minute where the dip is \(30^\circ\). If \(B_1\) and \(B_2\) are respectively the total magnetic field due to the earth at the two places, then the ratio \(B_1/B_2\) is best given by :"),
  opts("1.8", "2.2", "0.7", "3.6"),
  ["C"],
  p(img(23, 16, (185, 1035, 430, 1170), "the earth's magnetic field B at a place making the angle of dip delta with the horizontal plane"),
    r"\(\delta\) = angle of dip",
    r"\(\tau = \vec{m} \times \vec{B}\)",
    r"\(\Rightarrow \tau = -mB\sin\theta\)",
    r"\(\Rightarrow \tau = -mB\theta\) (small angular displacement)",
    r"\(\Rightarrow I\alpha = -m(B\cos\delta)\theta\)",
    r"\(\Rightarrow \alpha = -\left(\frac{mB\cos\delta}{I}\right)\theta\)",
    r"\(\omega^2 = \frac{mB\cos\delta}{I}\)",
    r"\(T = 2\pi\sqrt{\frac{I}{mB\cos\delta}}\)",
    r"\(\frac{T_1}{T_2} = \sqrt{\frac{B_2\cos\delta_2}{B_1\cos\delta_1}}\)",
    r"\(\frac{\left(\frac{60}{30}\right)}{\left(\frac{60}{40}\right)} = \sqrt{\frac{B_2\cos\delta_2}{B_1\cos\delta_1}}\)",
    r"\(\Rightarrow \left(\frac{4}{3}\right)^2 = \frac{B_2\cos\delta_2}{B_1\cos\delta_1}\)",
    r"\(\Rightarrow \frac{16}{9}\frac{\cos\delta_1}{\cos\delta_2} = \frac{B_2}{B_1}\)",
    r"\(\Rightarrow \frac{B_1}{B_2} = \frac{9}{16} \times \frac{\sqrt{3}\sqrt{2}}{2 \times 1}\)",
    r"\(= \frac{9 \times \sqrt{6}}{32}\)",
    r"\(= \frac{9 \times 2.44}{32}\)",
    r"\(= \frac{22}{32} = 0.7\)"))

at(17)

q(24, "Units and Measurement",
  p(r"Which of the following combinations has the dimension of electrical resistance (\(\epsilon_0\) is the permittivity of vacuum and \(\mu_0\) is the permeability of vacuum)?"),
  opts(r"\(\sqrt{\frac{\epsilon_0}{\mu_0}}\)", r"\(\frac{\epsilon_0}{\mu_0}\)", r"\(\frac{\mu_0}{\epsilon_0}\)", r"\(\sqrt{\frac{\mu_0}{\epsilon_0}}\)"),
  ["D"],
  p(r"\([\epsilon_0] = (M^{-1}L^{-3}T^4A^2)\)",
    r"\([\mu_0] = (M\,L\,T^{-2}A^{-2})\)",
    r"\([R] = (M\,L^2T^{-3}A^{-2})\)",
    r"\(R = \sqrt{\frac{\mu_0}{\epsilon_0}}\)"))

q(25, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p(r"The transfer characteristic curve of a transistor, having input and output resistance 100\(\Omega\) and 100 k\(\Omega\) respectively is shown in the figure. The voltage and power gain, are respectively:",
    img(25, 17, (180, 1205, 410, 1340), "graph of collector current I_C (in mA) against base current I_B (in microamp), a straight line through the points (100, 5), (200, 10) and (300, 15)")),
  opts(r"\(5 \times 10^4, 5 \times 10^5\)", r"\(5 \times 10^4, 5 \times 10^6\)", r"\(5 \times 10^4, 2.5 \times 10^6\)", r"\(2.5 \times 10^4, 2.5 \times 10^6\)"),
  ["C"],
  p(r"\(\beta = \frac{I_C}{I_B} = \frac{5 \times 10^{-3}}{100 \times 10^{-6}} = 50\)",
    r"Voltage gain \(= A_V = \frac{V_{output}}{V_{input}}\)",
    r"\(= \frac{I_{output}R_0}{I_{input}R_{in}}\)",
    r"\(= \left(\frac{I_c}{I_b}\right)\left(\frac{R_0}{R_{in}}\right)\)",
    r"\(= (\beta)\left(\frac{R_0}{R_{in}}\right)\)",
    r"\(= (50)\left[\frac{100 \times 10^3}{100}\right]\)",
    r"\(= 5 \times 10^4\)",
    r"Power gain \(= \beta^2\left(\frac{R_0}{R_i}\right)\)",
    r"\(= (50)^2 \times 10^3\)",
    r"\(= 25 \times 10^2 \times 10^3\)",
    r"\(= 2.5 \times 10^6\)"))

at(18)

q(26, "Thermal Properties of Matter",
  p(r"When \(M_1\) gram of ice at \(-10^\circ\)C (specific heat = 0.5 cal g<sup>-1</sup>\(^\circ\)C<sup>-1</sup>) is added to \(M_2\), gram of water at \(50^\circ\)C, finally no ice is left and the water is at \(0^\circ\)C. The value of latent heat of ice, in cal g<sup>-1</sup> is :"),
  opts(r"\(\frac{50M_2}{M_1} - 5\)", r"\(\frac{50M_2}{M_1}\)", r"\(\frac{5M_2}{M_1} - 5\)", r"\(\frac{5M_1}{M_2} - 50\)"),
  ["A"],
  p(img(26, 18, (195, 825, 700, 1035), "two beakers: on the left, M1 of ice at -10 degrees C placed in M2 of water at 50 degrees C; on the right, at equilibrium, M1 + M2 of water at 0 degrees C"),
    "Using energy conservation",
    r"\(E_{released\ by\ water} = E_{used\ by\ ice}\)",
    r"\(\Rightarrow M_2S_W(\Delta T)_{water} = M_1S_{ice}(\Delta T)_{ice} + M_1L_{fusion}\)",
    r"\(\Rightarrow M_2(1)(50) = M_1\left(\frac{1}{2}\right)(10) + M_1L_{fusion}\)",
    r"\(\Rightarrow 50M_2 - 5M_1 = M_1L_{fusion}\)",
    r"\(\Rightarrow L_f = \frac{50M_2 + 5M_1}{M_1}\)",
    r"\(\Rightarrow L_f = \frac{50M_2}{M_1} - 5\)"),
  note="The solution's line L_f = (50 M_2 + 5 M_1)/M_1 has a sign slip: the preceding line gives 50 M_2 - 5 M_1. The final line, 50 M_2 / M_1 - 5, is correct and matches option (1).")

at(19)

q(27, "System of Particles and Rotational Motion",
  p(r"A man (mass = 50 kg) and his son (mass =20 kg) are standing on a frictionless surface facing each other. The man pushes his son so that he starts moving at a speed of \(0.70\ \text{ms}^{-1}\) with respect to the man. The speed of the man with respect to the surface is :"),
  opts(r"\(0.28\ \text{ms}^{-1}\)", r"\(0.47\ \text{ms}^{-1}\)", r"\(0.20\ \text{ms}^{-1}\)", r"\(0.14\ \text{ms}^{-1}\)"),
  ["C"],
  p(img(27, 19, (185, 255, 770, 480), "man A of mass 50 kg moving left with speed V_A and son B of mass 20 kg moving right with speed V_B on a frictionless surface (mu = 0)"),
    r"\(\vec{V}_{B/A} = 0.7\ \text{m/s}\)",
    r"\(\Rightarrow \vec{V}_{B/S} - \vec{V}_{A/S} = 0.7\)",
    r"\(\Rightarrow V_B - (-V_A) = 0.7\)",
    r"\(\Rightarrow V_B + V_A = 0.7\)",
    r"\(\Rightarrow V_A + V_B = 0.7\)",
    r"Momentum conservation (\(\vec{F}_{ext} = 0\))",
    r"\(P_C = P_f\)",
    r"\(\Rightarrow 0 = 20(+V_B) + 50(-V_A)\)",
    r"\(\Rightarrow 2V_B = 5V_A\)",
    r"\(\Rightarrow V_B = \frac{5V_A}{2}\)",
    r"\(\Rightarrow V_A + \frac{5V_A}{2} = 0.7\)",
    r"\(\Rightarrow \frac{7V_A}{2} = 0.7\)",
    r"\(\Rightarrow V_A = 0.7\left(\frac{2}{7}\right)\)",
    r"\(\Rightarrow V_A = 0.2\ \text{m/s}\)"))

q(28, "Waves",
  p(r"A progressive wave travelling along the positive x-direction is represented by \(y(x,t) = A\sin(kx - \omega t + \phi)\). Its snapshot at t = 0 is given in the figure.",
    img(28, 19, (465, 1075, 730, 1285), "snapshot of the wave at t = 0: y against x, a sine-like curve with amplitude A that is zero at x = 0, goes below the axis for small positive x and above it for small negative x, with about three crests on each side"),
    r"For this wave, the phase \(\phi\) is :"),
  opts(r"\(\frac{\pi}{2}\)", r"\(\pi\)", "0", r"\(-\frac{\pi}{2}\)"),
  ["B"],
  p(r"\(Y = A\sin(kx - \omega t + \phi)\)",
    "At t = 0",
    r"\(Y = A\sin(kx + \phi)\)",
    img(28, 20, (185, 208, 770, 405), "graph of y = A sin(kx): zero at the origin and rising for positive x, with crests on both sides"),
    img(28, 20, (185, 405, 770, 601), "graph of y = -A sin(kx): zero at the origin and falling for positive x, the mirror image of the previous graph"),
    r"\(-A\sin(kx) = A\sin(kx + \phi)\)",
    r"\(\Rightarrow A\sin(kx + \pi) = A\sin(kx + \phi)\)",
    r"\(\Rightarrow \phi = \pi\)"))

at(20)

q(29, "Atoms",
  p(r"An excited He<sup>+</sup> ion emits two photons in succession, with wavelengths 108.5 nm and 30.4 nm, in making a transition to ground state. The quantum number n, corresponding to its initial excited state is (for photon of wavelength \(\lambda\), energy \(E = \frac{1240\ \text{eV}}{\lambda(\text{in nm})}\))."),
  opts("n = 4", "n = 6", "n = 5", "n = 7"),
  ["C"],
  p(img(29, 20, (185, 915, 365, 1135), "energy level diagram: a photon of energy E1 and wavelength lambda1 is emitted in a transition from level n to an intermediate level, then a photon of energy E2 and wavelength lambda2 in a transition down to n = 1"),
    r"\(E = E_1 + E_2\)",
    r"\(\Rightarrow 13.6(Z^2)\left[\frac{1}{1^2} - \frac{1}{n^2}\right] = \frac{1240}{108.5} + \frac{1240}{30.4}\)",
    r"\(\Rightarrow 13.6 \times 4\left[1 - \frac{1}{n^2}\right] = 11.43 + 40.79\)",
    r"\(\Rightarrow 1 - \frac{1}{n^2} = \frac{52.22}{54.4}\)",
    r"\(\Rightarrow \frac{1}{n^2} = 1 - \frac{52.22}{54.4}\)",
    r"\(\Rightarrow \frac{1}{n^2} = \frac{2.18}{54.4}\)",
    r"\(\Rightarrow n^2 = \frac{54.4}{2.18}\)",
    r"\(\Rightarrow n^2 = 25\)",
    r"\(\Rightarrow n = 5\)"))

at(21)

q(30, "Waves",
  p(r"A submarine (A) travelling at 18 km/hr is being chased along the line of its velocity by another submarine (B) travelling at 27 km/hr. B sends a sonar signal of 500 Hz to detect A and receives a reflected sound of frequency \(\nu\). The value of \(\nu\) is close to: (Speed of sound in water \(= 1500\ \text{ms}^{-1}\))"),
  opts("507 Hz", "504 Hz", "499 Hz", "502 Hz"),
  ["D"],
  p(img(30, 21, (185, 500, 700, 595), "submarine B behind submarine A, both moving to the right along the same line: B at 7.5 m/s and A at 5 m/s, B emitting a signal of frequency f0 = 500 Hz"),
    "v = speed of sound in water = 1500 m/s",
    r"frequency received by A \(= f' = \left[\frac{V - V_A}{V - V_B}\right]f_0 = \left[\frac{1500 - 5}{1500 - 7.5}\right]f_0\)",
    r"frequency received by B \(= f'' = \left[\frac{V + V_B}{V + V_A}\right]f' = \left[\frac{1500 + 7.5}{1500 + 5}\right]\left[\frac{1500 - 5}{1500 - 7.5}\right]f\)",
    r"\(f'' = \left(\frac{1500 + 7.5}{1500 - 7.5}\right)\left(\frac{1500 - 5}{1500 + 5}\right)(500)\)",
    r"\(= 502\ \text{Hz}\)"))

paper.save()
