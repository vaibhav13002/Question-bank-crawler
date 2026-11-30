"""JEE Advanced 2025 Paper 2, Physics (Q1 - Q16 as printed), from Resonance's question paper with answer key and text solutions; answers from the official final key."""
from transcribe.kit import Paper, opts, p

paper = Paper("2025-p2-phy")
q, img, at = paper.q, paper.img, paper.at

at(2)

q(1, "Units and Measurement",
  p(r"A temperature difference can generate e.m.f. in some materials. Let \(S\) be the e.m.f. produced per unit temperature difference between the ends of a wire, \(\sigma\) the electrical conductivity and \(K\) the thermal conductivity of the material of the wire. Taking M, L, T, I, and K as dimensions of mass, length, time, current and temperature, respectively, the dimensional formula of the quantity \(Z = \frac{S^2\sigma}{K}\) is:"),
  opts(r"\([M^0L^0T^0I^0K^0]\)", r"\([M^0L^0T^0I^0K^{-1}]\)", r"\([M^1L^2T^{-2}I^{-1}K^{-1}]\)", r"\([M^1L^2T^{-4}I^{-1}K^{-1}]\)"),
  ["B"],
  p(r"\(S = \frac{V}{\theta}\)",
    r"\(R = \frac{\ell}{\sigma A} = \frac{V}{i}\), so \(\sigma = \frac{\ell \times i}{A \times V}\)",
    r"\(H = KA\frac{\theta}{x}\), so \(K = \frac{Hx}{A\theta}\)",
    r"\(H = Vi\)",
    r"\(Z = \frac{S^2\sigma}{K} = \frac{V^2}{\theta^2}\times\frac{\ell i}{AV}\times\frac{A\theta}{Hx}\)",
    r"\(Z = \theta^{-1}\)"))

at(3)

q(2, "Electric Charges and Fields",
  p(r"Two co-axial conducting cylinders of same length \(\ell\) with radii \(\sqrt{2}\,R\) and \(2R\) are kept, as shown in Fig. 1. The charge on the inner cylinder is Q and the outer cylinder is grounded. The annular region between the cylinders is filled with a material of dielectric constant K = 5. Consider an imaginary plane of the same length \(\ell\) at a distance R from the common axis of the cylinders. This plane is parallel to the axis of the cylinders. The cross-sectional view of this arrangement is shown in Fig. 2. Ignoring edge effects, the flux of the electric field through the plane is (\(\epsilon_0\) is the permittivity of free space):",
    img(2, 3, (300, 247, 880, 557), "Fig. 1: two co-axial cylinders of length l with an imaginary plane parallel to the axis, the outer cylinder grounded; Fig. 2: cross-section with radii root 2 R and 2 R, charge Q on the inner cylinder and the plane at distance R from the axis")),
  opts(r"\(\frac{Q}{30\epsilon_0}\)", r"\(\frac{Q}{15\epsilon_0}\)", r"\(\frac{Q}{60\epsilon_0}\)", r"\(\frac{Q}{120\epsilon_0}\)"),
  ["C"],
  p(img(2, 3, (180, 665, 570, 1050), "cross-section of the two cylinders with the plane at distance R from the axis, meeting the inner circle at angle theta 1 and the outer circle at angle theta 2 measured from the axis"),
    r"\(\cos\theta_1 = \frac{R}{R\sqrt{2}}\), so \(\theta_1 = 45^\circ\)",
    r"\(\cos\theta_2 = \frac{R}{2R}\), so \(\theta_2 = 60^\circ\)",
    r"\(q = Q - Q\left(1 - \frac{1}{K}\right) = Q - Q\left(1 - \frac{1}{5}\right) = Q\times\frac{1}{5}\)",
    r"\(q_{in} = \frac{Q}{5}\times\frac{1}{2\pi}\times(60 - 45)^\circ\times 2 = \frac{Q}{5}\times\frac{1}{2\pi}\times 30^\circ = \frac{Q}{5}\times\frac{1}{2\pi}\times\frac{\pi}{6} = \frac{Q}{60}\)",
    r"\(\phi = \frac{q_{in}}{\epsilon_0} = \frac{Q}{60\epsilon_0}\)"),
  )

at(4)

q(3, "Oscillations",
  p(r"As shown in the figures, a uniform rod OO' of length \(\ell\) is hinged at the point O and held in place vertically between two walls using two massless springs of same spring constant. The springs are connected at the midpoint and at the top-end (O') of the rod, as shown in Fig. 1 and the rod is made to oscillate by a small angular displacement. The frequency of oscillation of the rod is \(f_1\). On the other hand, if both the springs are connected at the midpoint of the rod, as shown in Fig. 2 and the rod is made to oscillate by a small angular displacement, then the frequency of oscillation is \(f_2\). Ignoring gravity and assuming motion only in the plane of the diagram, the value of \(\frac{f_1}{f_2}\) is:",
    img(3, 4, (200, 470, 960, 728), "Figure 1: rod OO' hinged at O with one spring at its midpoint and one at its top end O' attached to the walls; Figure 2: both springs attached at the midpoint of the rod, one on each side")),
  opts("2", r"\(\sqrt{2}\)", r"\(\sqrt{\frac{5}{2}}\)", r"\(\sqrt{\frac{2}{5}}\)"),
  ["C"],
  p(r"Figure 1: \(\tau_1 = F_1\times\frac{\ell}{2} + F_2\times\ell\), with \(F_1 = kx_1 = k\times\frac{\ell}{2}\times\theta\)",
    r"\(\tau_1 = k\frac{\ell}{2}\theta\times\frac{\ell}{2} + k\ell^2\theta = k\ell^2\theta\left(\frac{5}{4}\right) = I\alpha_1\)",
    r"\(\omega_1^2 = \frac{k\ell^2}{I}\times\frac{5}{4}\)",
    r"Figure 2: \(\tau_2 = k\left(\frac{\ell}{2}\right)^2\theta(1+1) = I\alpha_2\), so \(\omega_2^2 = \frac{k\ell^2}{2I}\)",
    r"\(\frac{\omega_1}{\omega_2} = \frac{f_1}{f_2} = \sqrt{\frac{5}{4}\times 2} = \sqrt{\frac{5}{2}}\)"))

at(5)

q(4, "Gravitation",
  p(r"Consider a star of mass \(m_2\) kg revolving in a circular orbit around another star of mass \(m_1\) kg with \(m_1 \gg m_2\). The heavier star slowly acquires mass from the lighter star at a constant rate of \(\gamma\) kg/s. In this transfer process, there is no other loss of mass. If the separation between the centers of the stars is r, then its relative rate of change \(\frac{1}{r}\frac{dr}{dt}\) (in \(\mathrm{s^{-1}}\)) is given by:"),
  opts(r"\(-\frac{3\gamma}{2m_2}\)", r"\(-\frac{2\gamma}{m_2}\)", r"\(-\frac{2\gamma}{m_1}\)", r"\(-\frac{3\gamma}{2m_1}\)"),
  ["A", "B", "C", "D"],
  p(img(4, 5, (170, 320, 380, 530), "star m2 in a circular orbit of radius r around the heavier star m1 at the centre"),
    r"\(\frac{dm_2}{dt} = -\lambda\), \(\frac{dm_1}{dt} = +\lambda\), with \(m_1 \gg m_2\)",
    r"Angular momentum \(L = m_2 v r = m_2\sqrt{\frac{Gm_1}{r}}\times r\)",
    r"\(\ln L = \ln m_2 + \frac{1}{2}\ln r + \frac{1}{2}\ln m_1\)",
    r"\(0 = \frac{1}{m_2}\frac{dm_2}{dt} + \frac{1}{2}\frac{1}{r}\frac{dr}{dt} + \frac{1}{2}\frac{1}{m_1}\frac{dm_1}{dt}\)",
    r"\(0 = \frac{1}{m_2}(-\lambda) + \frac{1}{2r}\frac{dr}{dt} + \frac{\lambda}{2m_1}\)",
    r"Since \(m_1 \gg m_2\), \(\frac{1}{m_1} \ll \frac{1}{m_2}\), so \(\frac{\lambda}{m_2} = \frac{1}{2r}\frac{dr}{dt}\)",
    r"\(\frac{1}{r}\frac{dr}{dt} = \frac{2\lambda}{m_2}\)"),
  status="BONUS",
  note="Official key: marks to all. Resonance's answer: Bonus or B.")

at(6)

q(5, "Electrostatic Potential and Capacitance",
  p(r"A positive point charge of \(10^{-8}\) C is kept at a distance of 20 cm from the center of a neutral conducting sphere of radius 10 cm. The sphere is then grounded and the charge on the sphere is measured. The grounding is then removed and subsequently the point charge is moved by a distance of 10 cm further away from the center of the sphere along the radial direction. Taking \(\frac{1}{4\pi\epsilon_0} = 9\times10^9\ \mathrm{Nm^2/C^2}\) (where \(\epsilon_0\) is the permittivity of free space), which of the following statements is/are correct:"),
  opts(r"Before the grounding, the electrostatic potential of the sphere is 450 V.",
       r"Charge flowing from the sphere to the ground because of grounding is \(5\times10^{-9}\) C.",
       r"After the grounding is removed, the charge on the sphere is \(-5\times10^{-9}\) C.",
       r"The final electrostatic potential of the sphere is 300 V."),
  ["A", "B", "C"],
  p(img(5, 6, (180, 1010, 460, 1180), "a point charge q at distance r from the centre of a conducting sphere of radius R which is connected to the ground"),
    r"Let \(q = 10^{-8}\) C, \(r = 20\) cm, \(R = 10\) cm, and let x be the induced charge on the sphere.",
    r"(A) Before grounding the sphere is neutral and its potential is that due to q at the centre: \(V = \frac{kq}{r} = \frac{9\times10^9\times10^{-8}}{0.2} = 450\) V.",
    r"(B) On grounding, \(V = \frac{kq}{r} + \frac{kx}{R} = 0\), so \(x = -q\frac{R}{r} = -10^{-8}\times\frac{10}{20} = -5\times10^{-9}\) C. The charge flowing to the ground is \(-x = 5\times10^{-9}\) C.",
    r"(C) The charge on the sphere after the grounding is removed is \(x = -5\times10^{-9}\) C.",
    r"(D) With the point charge now at \(r' = 30\) cm: \(V' = \frac{kq}{0.3} + \frac{k(-5\times10^{-9})}{0.1} = 300 + (-450) = -150\) V, not 300 V."))

at(7)

q(6, "Ray Optics and Optical Instruments",
  p(r"Two identical concave mirrors each of focal length f are facing each other as shown in the schematic diagram. The focal length f is much larger than the size of the mirrors. A glass slab of thickness t and refractive index \(n_0\) is kept equidistant from the mirrors and perpendicular to their common principal axis. A monochromatic point light source S is embedded at the center of the slab on the principal axis, as shown in the schematic diagram. For the image to be formed on S itself, which of the following distances between the two mirrors is/are correct:",
    img(6, 7, (390, 725, 790, 1010), "two identical concave mirrors of focal length f facing each other, with a glass slab of thickness t and refractive index n0 midway between them and a point source S at its centre on the principal axis")),
  opts(r"\(4f + \left(1 - \frac{1}{n_0}\right)t\)", r"\(2f + \left(1 - \frac{1}{n_0}\right)t\)", r"\(4f + (n_0 - 1)t\)", r"\(2f + (n_0 - 1)t\)"),
  ["A", "B"],
  p(r"Let \(d_1\) be the apparent distance of the image of S from the plane surface of the slab: \(d_1 = \frac{t}{2\mu_0}\) (here \(\mu_0 = n_0\)). Let x be the distance of that apparent position from the mirror's pole.",
    r"Case 1: the image is formed at the centre of curvature: \(d_1 + x = R\), so \(x = R - \frac{t}{2\mu_0}\).",
    r"Separation \(= 2x + t = 2R - \frac{t}{\mu_0} + t = 4f + t\left(1 - \frac{1}{\mu_0}\right)\).",
    r"Case 2: the image is formed at the focus: \(d_1 + x = f\), so \(x = f - \frac{t}{2\mu_0}\).",
    r"Separation \(= 2x + t = 2f - \frac{t}{\mu_0} + t = 2f + t\left(1 - \frac{1}{\mu_0}\right)\)."),
  multi=True)

at(8)

q(7, "Electric Charges and Fields",
  p(r"Six infinitely large and thin non-conducting sheets are fixed in configurations I and II. As shown in the figure, the sheets carry uniform surface charge densities which are indicated in terms of \(\sigma_0\). The separation between any two consecutive sheets is 1 \(\mu\)m. The various regions between the sheets are denoted as 1, 2, 3, 4 and 5. If \(\sigma_0 = 9\ \mu\mathrm{C/m^2}\), then which of the following statements is/are correct: (Take permittivity of free space \(\epsilon_0 = 9\times10^{-12}\) F/m)",
    img(7, 8, (340, 745, 840, 1000), "Configuration I: six parallel sheets with charge densities +sigma0, -sigma0, +sigma0, -sigma0, +sigma0, -sigma0 and regions 1 to 5 between them; Configuration II: the same with +sigma0/2 on the first sheet and -sigma0/2 on the last sheet")),
  opts(r"In region 4 of the configuration I, the magnitude of the electric field is zero.",
       r"In region 3 of the configuration II, the magnitude of the electric field is \(\frac{\sigma_0}{\epsilon_0}\).",
       r"Potential difference between the first and the last sheets of the configuration I is 5 V.",
       r"Potential difference between the first and the last sheets of the configuration II is zero."),
  ["A"],
  p(r"Configuration I: \(E_1 = \frac{\sigma_0}{\epsilon_0}\), \(E_2 = 0\), \(E_3 = \frac{\sigma_0}{\epsilon_0}\), \(E_4 = 0\), \(E_5 = \frac{\sigma_0}{\epsilon_0}\)",
    r"\(V = 3\frac{\sigma_0}{\epsilon_0}d_0 = \frac{3\times10^{-6}\times9\times10^{-6}}{9\times10^{-12}} = 3\) V",
    r"Configuration II: \(E_1 = \frac{\sigma_0}{2\epsilon_0}\), \(E_2 = -\frac{\sigma_0}{2\epsilon_0}\), \(E_3 = \frac{\sigma_0}{2\epsilon_0}\), \(E_4 = -\frac{\sigma_0}{2\epsilon_0}\), \(E_5 = \frac{\sigma_0}{2\epsilon_0}\)",
    r"\(V = \frac{\sigma_0}{2\epsilon_0}\times d = 0.5\) V"),
  multi=True,
  note="Resonance's working is garbled in places; the solution is reproduced with the field values cleaned up. Only (A) is correct: in configuration I the field in region 4 is zero, the potential difference between the end sheets is 3 V (not 5 V), and in configuration II the field in region 3 is sigma0/(2 epsilon0) and the potential difference is 0.5 V.")

at(9)

q(8, "Thermodynamics",
  p(r"The efficiency of a Carnot engine operating with a hot reservoir kept at a temperature of 1000 K is 0.4. It extracts 150 J of heat per cycle from the hot reservoir. The work extracted from this engine is being fully used to run a heat pump which has a coefficient of performance 10. The hot reservoir of the heat pump is at a temperature of 300 K. Which of the following statements is/are correct:"),
  opts(r"Work extracted from the Carnot engine in one cycle is 60 J.",
       r"Temperature of the cold reservoir of the Carnot engine is 600 K.",
       r"Temperature of the cold reservoir of the heat pump is 270 K.",
       r"Heat supplied to the hot reservoir of the heat pump in one cycle is 540 J."),
  ["A", "B", "C"],
  p(r"\(\eta = 1 - \frac{T_2}{T_1}\Rightarrow 0.4 = 1 - \frac{T_2}{1000}\Rightarrow T_2 = 600\) K",
    r"\(\frac{Q_2}{Q_1} = \frac{T_2}{T_1}\Rightarrow\frac{Q_2}{150} = \frac{600}{1000}\Rightarrow Q_2 = 90\) J",
    r"\(W = Q_1 - Q_2 = 150 - 90 = 60\) J",
    img(8, 10, (170, 235, 700, 560), "a Carnot engine between 1000 K and 600 K with Q1 = 150 J, Q2 = 90 J and W = 60 J, driving a heat pump between the environment (cold reservoir) and the room (hot reservoir at 300 K)"),
    r"COP of the heat pump \(= \frac{\text{output}}{\text{input}} = \frac{Q_{more}}{W}\), so \(10 = \frac{Q_{more}}{60}\Rightarrow Q_{more} = 600\) J",
    r"\(W = Q_{more} - Q_{less}\Rightarrow 60 = 600 - Q_{less}\Rightarrow Q_{less} = 540\) J",
    r"Assuming a Carnot cycle in the heat pump: \(\frac{Q_{more}}{Q_{less}} = \frac{T_{more}}{T_{less}}\Rightarrow\frac{600}{540} = \frac{300}{T_{less}}\Rightarrow T_{less} = 270\) K",
    r"So the correct answer is (A, B, C)."),
  multi=True)

at(11)

q(9, "Moving Charges and Magnetism",
  p(r"A conducting solid sphere of radius R and mass M carries a charge Q. The sphere is rotating about an axis passing through its center with a uniform angular speed \(\omega\). The ratio of the magnitudes of the magnetic dipole moment to the angular momentum about the same axis is given as \(\alpha\frac{Q}{2M}\). The value of \(\alpha\) is ___"),
  [],
  {"value": 1.66, "tolerance": 0.01},
  p(r"\(\frac{M}{L} = ?\) For a rotating charged body, \(\frac{M}{L} = \frac{q}{2m}\).",
    r"For the magnetic moment M we consider a hollow sphere (the charge of a conductor sits on its surface): \(M = \frac{q}{2m}\times\frac{2}{3}mR^2\times\omega\)",
    r"For the solid sphere: \(L = I\omega = \frac{2}{5}mR^2\omega\)",
    r"\(\frac{M}{L} = \frac{q}{2m}\times\frac{5}{3}\)",
    r"\(\alpha = \frac{5}{3}\)"),
  note="Official answer range 1.65 to 1.67 (5/3). Resonance prints 6.67 on its answer line, but its own working gives 5/3.")

q(10, "Atoms",
  p(r"A hydrogen atom, initially at rest in its ground state, absorbs a photon of frequency \(\nu_1\) and ejects the electron with a kinetic energy of 10 eV. The electron then combines with a positron at rest to form a positronium atom in its ground state and simultaneously emits a photon of frequency \(\nu_2\). The center of mass of the resulting positronium atom moves with a kinetic energy of 5 eV. It is given that positron has the same mass as that of electron and the positronium atom can be considered as a Bohr atom, in which the electron and the positron orbit around their center of mass. Considering no other energy loss during the whole process, the difference between the two photon energies (in eV) is ___"),
  [],
  {"value": 11.8, "tolerance": 0.1},
  p(r"\(E_1 = (13.6 + 10)\) eV \(= 23.6\) eV \(= h\nu_1\)",
    r"For the positronium atom in its ground state (n = 1), the energy is \(E = -\frac{13.6}{2}\) eV, and its centre of mass has K.E. = 5 eV.",
    r"\(E_2 = \left[10 - \left(5 - \frac{13.6}{2}\right)\right]\) eV \(= 11.8\) eV",
    r"\(\Delta E = E_1 - E_2 = 23.6 - 11.8 = 11.8\) eV"),
  note="Official answer range 11.7 to 11.9.")

at(12)

q(11, "Thermodynamics",
  p(r"An ideal monatomic gas of n moles is taken through a cycle WXYZW consisting of consecutive adiabatic and isobaric quasi-static processes, as shown in the schematic V-T diagram. The volume of the gas at W, X and Y points are, 64 cm<sup>3</sup>, 125 cm<sup>3</sup> and 250 cm<sup>3</sup>, respectively. If the absolute temperature of the gas \(T_W\) at the point W is such that \(nRT_W = 1\) J (R is the universal gas constant), then the amount of heat absorbed (in J) by the gas along the path XY is ___",
    img(11, 12, (490, 205, 710, 435), "V-T diagram of the cycle W, X, Y, Z: W to X and Y to Z curved adiabats, X to Y a straight line through the origin, Z to W a straight line through the origin")),
  [],
  {"value": 1.6, "tolerance": 0},
  p(r"\(Q_{xy} = \Delta U + W = \frac{nR(T_y - T_x)}{\gamma - 1} + nR(T_y - T_x) = nR(T_y - T_x)\left[\frac{1}{5/3 - 1} + 1\right] = \frac{5}{2}nR(T_y - T_x)\) ...(1)",
    r"Process W to X (adiabatic): \(T_wV_w^{\gamma-1} = T_xV_x^{\gamma-1}\), so \(T_x = T_w\left(\frac{V_w}{V_x}\right)^{\gamma-1} = T_w\left(\frac{64}{125}\right)^{2/3} = \frac{16}{25}T_w\) ...(2)",
    r"Process X to Y (isobaric): \(\frac{T_y}{V_y} = \frac{T_x}{V_x}\), so \(T_y = T_x\left(\frac{250}{125}\right) = 2T_x\) ...(3)",
    r"From (1), (2) and (3): \(Q_{xy} = \frac{5}{2}nR[2T_x - T_x] = \frac{5}{2}nRT_x = \frac{5}{2}nR\frac{16}{25}T_w = \frac{8}{5}nRT_w = 1.6\) J"))

at(13)

q(12, "Gravitation",
  p(r"A geostationary satellite above the equator is orbiting around the earth at a fixed distance \(r_1\) from the center of the earth. A second satellite is orbiting in the equatorial plane in the opposite direction to the earth's rotation, at a distance \(r_2\) from the center of the earth, such that \(r_1 = 1.21\,r_2\). The time period of the second satellite as measured from the geostationary satellite is \(\frac{24}{p}\) hours. The value of p is ___"),
  [],
  {"value": 2.35, "tolerance": 0.05},
  p(r"\(r_1 = 1.21\,r_2\), \(T_1 = 24\) hr",
    r"\(\frac{T_2}{T_1} = \left(\frac{r_2}{r_1}\right)^{3/2} = \left(\frac{100}{121}\right)^{3/2}\), so \(T_2 = \left(\frac{10}{11}\right)^3\times24 = \frac{24}{(1.1)^3}\) hr ...(1)",
    r"The satellites move in opposite directions, so the time period seen from the geostationary satellite is \(T = \frac{2\pi}{\omega_1 + \omega_2}\):",
    r"\(\frac{1}{T} = \frac{1}{T_1} + \frac{1}{T_2} = \frac{1}{24} + \frac{1}{24}(1.1)^3 = \frac{1}{24}\left[1 + (1.1)^3\right]\)",
    r"\(T = \frac{24}{1 + (1.1)^3} = \frac{24}{2.331}\), so \(p = 2.331\)"),
  note="Official answer range 2.3 to 2.4.")

q(13, "Kinetic Theory",
  p(r"The left and right compartments of a thermally isolated container of length L are separated by a thermally conducting, movable piston of area A. The left and right compartments are filled with \(\frac{3}{2}\) and 1 moles of an ideal gas, respectively. In the left compartment the piston is attached by a spring with spring constant k and natural length \(\frac{2L}{5}\). In thermodynamic equilibrium, the piston is at a distance \(\frac{L}{2}\) from the left and right edges of the container as shown in the figure. Under the above conditions, if the pressure in the right compartment is \(P = \frac{kL}{A}\alpha\), then the value of \(\alpha\) is ___",
    img(13, 13, (480, 1120, 710, 1290), "a container of length L divided by a piston at its middle, with a spring attached to the piston in the left compartment and the left compartment of length L/2")),
  [],
  {"value": 0.2, "tolerance": 0},
  p(img(13, 14, (170, 115, 400, 278), "free-body diagram of the piston: force P_R A and the spring force kx to the left, force P_L A to the right"),
    r"\(x = 0.5L - 0.4L = 0.1L\)",
    r"\(kx = (P_L - P_R)A\)",
    r"\(P_L = \frac{\frac{3}{2}RT}{\frac{L}{2}A}\), \(P_R = \frac{1\times RT}{\frac{L}{2}A}\) (the piston is thermally conducting, so both gases are at the same temperature T)",
    r"\(\therefore k\times0.1L = \frac{RT}{LA}(3 - 2)A\), so \(k\times0.1L = \frac{RT}{L}\)",
    r"\(\therefore P_R = \frac{RT}{AL}\times2 = \frac{k\times0.1L}{A}\times2 = 0.2\frac{kL}{A}\)"))

at(14)

q(14, "Wave Optics",
  p(r"In a Young's double slit experiment, a combination of two glass wedges A and B, having refractive indices 1.7 and 1.5, respectively, are placed in front of the slits, as shown in the figure. The separation between the slits is d = 2 mm and the shortest distance between the slits and the screen is D = 2 m. Thickness of the combination of the wedges is t = 12 \(\mu\)m. The value of \(\ell\) as shown in the figure is 1 mm. Neglect any refraction effect at the slanted interface of the wedges. Due to the combination of the wedges, the central maximum shifts (in mm) with respect to O by ___",
    img(14, 14, (420, 945, 780, 1195), "two slits a distance d apart in front of a screen at distance D with central point O; wedge A (above) and wedge B (below) of combined thickness t, each extending a length l beyond the slits")),
  [],
  {"value": 1.2, "tolerance": 0},
  p(img(14, 15, (180, 110, 560, 380), "the combined wedges of total thickness 12 micrometres across the 2 mm slit separation d, with the slanted interface and the thicknesses 9 and x marked"),
    r"\(\tan\theta = \frac{12}{4} = 3 = \frac{x}{1}\)",
    r"\(x_1 = \mu_2\times3 + \mu_1\times9\) and \(x_2 = \mu_2\times9 + \mu_1\times3\)",
    r"\(\Delta x = x_1 - x_2 = 6(\mu_1 - \mu_2) = 6\times0.2 = 1.2\ \mu\mathrm{m} = 1.2\times10^{-3}\) mm",
    r"\(\Delta x = d\sin\theta = d\times\frac{y_0}{D}\), so \(y_0 = \frac{D}{d}\times\Delta x = \frac{1.2\times2\times10^{-3}}{2}\) m \(= 1.2\) mm"))

at(15)

q(15, "Laws of Motion",
  p(r"A projectile of mass 200 g is launched in a viscous medium at an angle 60\(^\circ\) with the horizontal, with an initial velocity of 270 m/s. It experiences a viscous drag force \(\vec{F} = -c\vec{v}\) where the drag coefficient c = 0.1 kg/s and \(\vec{v}\) is the instantaneous velocity of the projectile. The projectile hits a vertical wall after 2 s. Taking e = 2.7, the horizontal distance of the wall from the point of projection (in m) is ___"),
  [],
  {"value": 169, "tolerance": 2},
  p(r"m = 200 g = 0.2 kg, \(\theta = 60^\circ\), u = 270 m/s, \(u_x = u\cos\theta = 270\times\frac{1}{2} = 135\) m/s",
    r"Horizontal motion: \(0.2\frac{dv_x}{dt} = -0.1v_x\), so \(2\frac{dv_x}{v_x} = -dt\)",
    r"\(2\ln\frac{v_x}{135} = -t\Rightarrow v_x = 135\,e^{-t/2} = \frac{dx}{dt}\)",
    r"\(x = -270\,e^{-t/2}\Big|_0^t = -270\left(e^{-t/2} - 1\right)\)",
    r"For the first 2 s: \(x = 270\left(1 - e^{-1}\right) = 170\) m"),
  note="Official answer range 167 to 171.")

at(16)

q(16, "Waves",
  p(r"An audio transmitter (T) and a receiver (R) are hung vertically from two identical massless strings of length 8 m with their pivots well separated along the X axis. They are pulled from the equilibrium position in opposite directions along the X axis by a small angular amplitude \(\theta_0 = \cos^{-1}(0.9)\) and released simultaneously. If the natural frequency of the transmitter is 660 Hz and the speed of sound in air is 330 m/s, the maximum variation in the frequency (in Hz) as measured by the receiver (Take the acceleration due to gravity g = 10 m/s<sup>2</sup>) is ___",
    img(16, 16, (350, 545, 850, 715), "a transmitter T and a receiver R hanging from strings of length 8 m at separate pivots, each pulled to angle theta0 on opposite sides of the vertical, with the X and Y axes and g marked")),
  [],
  {"value": 29.5, "tolerance": 3.5},
  p(r"Let the speed at the lowest point be \(v_0\): \(mgh = \frac{1}{2}mv_0^2\)",
    r"\(v_0 = \sqrt{2g\ell(1 - \cos\theta_0)} = \sqrt{2g\ell\times0.1} = \sqrt{2\times10\times8\times0.1} = 4\) m/s",
    r"\(\Delta f = f_{max} - f_{min}\), with \(f_{max} = f_0\frac{v + v_0}{v - v_0}\) and \(f_{min} = f_0\frac{v - v_0}{v + v_0}\)",
    r"\(\Delta f = f_0\frac{(v + v_0)^2 - (v - v_0)^2}{v^2 - v_0^2} = f_0\frac{4vv_0}{v^2 - v_0^2}\approx f_0\frac{4v_0}{v} = \frac{660\times4\times4}{330} = 32\) Hz"),
  note="Official answer range 26 to 33.")

paper.save()
