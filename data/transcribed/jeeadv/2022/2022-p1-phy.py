"""JEE Advanced 2022 Paper 1, Physics (Q1 - Q18 as printed), from the official question paper; answers from Resonance's answer key."""
from transcribe.kit import Paper, opts, p

paper = Paper("2022-p1-phy")
q, img, at = paper.q, paper.img, paper.at

at(10)

q(1, "Gravitation",
  p(r"Two spherical stars \(A\) and \(B\) have densities \(\rho_A\) and \(\rho_B\), respectively. \(A\) and \(B\) have the same radius, and their masses \(M_A\) and \(M_B\) are related by \(M_B = 2M_A\). Due to an interaction process, star \(A\) loses some of its mass, so that its radius is halved, while its spherical shape is retained, and its density remains \(\rho_A\). The entire mass lost by \(A\) is deposited as a thick spherical shell on \(B\) with the density of the shell being \(\rho_A\). If \(v_A\) and \(v_B\) are the escape velocities from \(A\) and \(B\) after the interaction process, the ratio \(\frac{v_B}{v_A} = \sqrt{\frac{10n}{15^{1/3}}}\). The value of \(n\) is ____."),
  [], {"value": 2.3, "tolerance": 0.01}, None)

q(2, "Nuclei",
  p(r"The minimum kinetic energy needed by an alpha particle to cause the nuclear reaction \({}^{16}_{7}\mathrm{N} + {}^{4}_{2}\mathrm{He} \rightarrow {}^{1}_{1}\mathrm{H} + {}^{19}_{8}\mathrm{O}\) in a laboratory frame is \(n\) (in \(MeV\)). Assume that \({}^{16}_{7}\mathrm{N}\) is at rest in the laboratory frame. The masses of \({}^{16}_{7}\mathrm{N}\), \({}^{4}_{2}\mathrm{He}\), \({}^{1}_{1}\mathrm{H}\) and \({}^{19}_{8}\mathrm{O}\) can be taken to be 16.006 \(u\), 4.003 \(u\), 1.008 \(u\) and 19.003 \(u\), respectively, where 1 \(u\) = 930 \(MeV c^{-2}\). The value of \(n\) is ____."),
  [], {"value": 2.32, "tolerance": 0.01}, None)

q(3, "Electrostatic Potential and Capacitance",
  p(r"In the following circuit \(C_1 = 12\ \mu F\), \(C_2 = C_3 = 4\ \mu F\) and \(C_4 = C_5 = 2\ \mu F\). The charge stored in \(C_3\) is ____ \(\mu C\).",
    img(3, 10, (410, 810, 720, 960), "a circuit of capacitors C1 to C5 between a 6 V battery on the left and a 2 V battery on the right")),
  [], {"value": 8, "tolerance": 0}, None)

q(4, "Ray Optics and Optical Instruments",
  p(r"A rod of length 2 \(cm\) makes an angle \(\frac{2\pi}{3}\) \(rad\) with the principal axis of a thin convex lens. The lens has a focal length of 10 \(cm\) and is placed at a distance of \(\frac{40}{3}\) \(cm\) from the object as shown in the figure. The height of the image is \(\frac{30\sqrt{3}}{13}\) \(cm\) and the angle made by it with respect to the principal axis is \(\alpha\) \(rad\). The value of \(\alpha\) is \(\frac{\pi}{n}\) \(rad\), where \(n\) is ____.",
    img(4, 10, (380, 1150, 890, 1370), "a rod inclined at 2 pi by 3 to the principal axis, 40 by 3 cm to the left of a convex lens, and its inclined image of height 30 root 3 by 13 cm to the right of the lens making angle alpha with the axis")),
  [], {"value": 6, "tolerance": 0}, None)

at(11)

q(5, "System of Particles and Rotational Motion",
  p(r"At time \(t = 0\), a disk of radius 1 \(m\) starts to roll without slipping on a horizontal plane with an angular acceleration of \(\alpha = \frac{2}{3}\) \(rad\ s^{-2}\). A small stone is stuck to the disk. At \(t = 0\), it is at the contact point of the disk and the plane. Later, at time \(t = \sqrt{\pi}\) \(s\), the stone detaches itself and flies off tangentially from the disk. The maximum height (in \(m\)) reached by the stone measured from the plane is \(\frac{1}{2} + \frac{x}{10}\). The value of \(x\) is ____. [Take \(g = 10\ m\ s^{-2}\).]"),
  [], {"value": 0.52, "tolerance": 0.01}, None)

q(6, "System of Particles and Rotational Motion",
  p(r"A solid sphere of mass 1 \(kg\) and radius 1 \(m\) rolls without slipping on a fixed inclined plane with an angle of inclination \(\theta = 30^\circ\) from the horizontal. Two forces of magnitude 1 \(N\) each, parallel to the incline, act on the sphere, both at distance \(r = 0.5\ m\) from the center of the sphere, as shown in the figure. The acceleration of the sphere down the plane is ____ \(m s^{-2}\). (Take \(g = 10\ m\ s^{-2}\).)",
    img(6, 11, (410, 460, 730, 710), "a solid sphere on an incline of angle theta with two parallel forces along the incline applied at distance r on either side of the centre")),
  [], {"value": 2.86, "tolerance": 0.01}, None)

q(7, "Electromagnetic Induction",
  p(r"Consider an LC circuit, with inductance \(L = 0.1\ H\) and capacitance \(C = 10^{-3}\ F\), kept on a plane. The area of the circuit is 1 \(m^2\). It is placed in a constant magnetic field of strength \(B_0\) which is perpendicular to the plane of the circuit. At time \(t = 0\), the magnetic field strength starts increasing linearly as \(B = B_0 + \beta t\) with \(\beta = 0.04\ T s^{-1}\). The maximum magnitude of the current in the circuit is ____ \(mA\)."),
  [], {"value": 4, "tolerance": 0}, None)

q(8, "Motion in a Plane",
  p(r"A projectile is fired from horizontal ground with speed \(v\) and projection angle \(\theta\). When the acceleration due to gravity is \(g\), the range of the projectile is \(d\). If at the highest point in its trajectory, the projectile enters a different region where the effective acceleration due to gravity is \(g' = \frac{g}{0.81}\), then the new range is \(d' = nd\). The value of \(n\) is ____."),
  [], {"value": 0.95, "tolerance": 0.01}, None)

at(13)

q(9, "Electrostatic Potential and Capacitance",
  p(r"A medium having dielectric constant \(K \gt 1\) fills the space between the plates of a parallel plate capacitor. The plates have large area, and the distance between them is \(d\). The capacitor is connected to a battery of voltage \(V\), as shown in Figure (a). Now, both the plates are moved by a distance of \(\frac{d}{2}\) from their original positions, as shown in Figure (b).",
    img(9, 13, (280, 230, 930, 530), "Figure (a): a dielectric slab of thickness d filling the gap between the plates, connected to a battery V; Figure (b): both plates moved outward by d by 2, leaving an air gap of d by 2 on each side of the slab"),
    "In the process of going from the configuration depicted in Figure (a) to that in Figure (b), which of the following statement(s) is(are) correct?"),
  opts(r"The electric field inside the dielectric material is reduced by a factor of \(2K\).",
       r"The capacitance is decreased by a factor of \(\frac{1}{K+1}\).",
       r"The voltage between the capacitor plates is increased by a factor of \((K+1)\).",
       r"The work done in the process <b>DOES NOT</b> depend on the presence of the dielectric material."),
  ["B"], None, multi=True)

at(14)

q(10, "Current Electricity",
  p(r"The figure shows a circuit having eight resistances of 1 \(\Omega\) each, labelled \(R_1\) to \(R_8\), and two ideal batteries with voltages \(\mathcal{E}_1 = 12\ V\) and \(\mathcal{E}_2 = 6\ V\).",
    img(10, 14, (355, 155, 930, 650), "a diamond-shaped circuit of eight 1 ohm resistors R1 to R8 with batteries E1 and E2 on the horizontal arms and R2, R4 on the vertical arm"),
    "Which of the following statement(s) is(are) correct?"),
  opts(r"The magnitude of current flowing through \(R_1\) is 7.2 A.",
       r"The magnitude of current flowing through \(R_2\) is 1.2 A.",
       r"The magnitude of current flowing through \(R_3\) is 4.8 A.",
       r"The magnitude of current flowing through \(R_5\) is 2.4 A."),
  ["A", "B", "C", "D"], None, multi=True)

at(15)

q(11, "Mechanical Properties of Fluids",
  p(r"An ideal gas of density \(\rho = 0.2\ kg\ m^{-3}\) enters a chimney of height \(h\) at the rate of \(\alpha = 0.8\ kg\ s^{-1}\) from its lower end, and escapes through the upper end as shown in the figure. The cross-sectional area of the lower end is \(A_1 = 0.1\ m^2\) and the upper end is \(A_2 = 0.4\ m^2\). The pressure and the temperature of the gas at the lower end are 600 \(Pa\) and 300 \(K\), respectively, while its temperature at the upper end is 150 \(K\). The chimney is heat insulated so that the gas undergoes adiabatic expansion. Take \(g = 10\ m\ s^{-2}\) and the ratio of specific heats of the gas \(\gamma = 2\). Ignore atmospheric pressure.",
    img(11, 15, (500, 295, 750, 555), "a chimney of height h narrowing to area A1 at the bottom and widening to area A2 at the top, with arrows showing gas flowing upward"),
    "Which of the following statement(s) is(are) correct?"),
  opts(r"The pressure of the gas at the upper end of the chimney is 300 \(Pa\).",
       r"The velocity of the gas at the lower end of the chimney is 40 \(m\ s^{-1}\) and at the upper end is 20 \(m\ s^{-1}\).",
       r"The height of the chimney is 590 \(m\).",
       r"The density of the gas at the upper end is 0.05 \(kg\ m^{-3}\)."),
  ["B"], None, multi=True, status="NEEDS_REVIEW",
  note="Resonance's key reads \"B or BC\" (two alternatives). Working it out gives only B: p2 = 600(150/300)^2 = 150 Pa (A false), density at the upper end 0.1 kg/m^3 (D false), v1 = 40 and v2 = 20 m/s (B true), and the energy balance (gamma/(gamma-1))p/rho + v^2/2 + gh = constant gives h = 360 m, not 590 m (C false). Check against the official key.")

q(12, "Ray Optics and Optical Instruments",
  p(r"Three plane mirrors form an equilateral triangle with each side of length \(L\). There is a small hole at a distance \(l \gt 0\) from one of the corners as shown in the figure. A ray of light is passed through the hole at an angle \(\theta\) and can only come out through the same hole. The cross section of the mirror configuration and the ray of light lie on the same plane.",
    img(12, 15, (470, 985, 760, 1235), "an equilateral triangle of plane mirrors of side L with a small hole on the base at distance l from the right corner, and a ray entering the hole at angle theta"),
    "Which of the following statement(s) is(are) correct?"),
  opts(r"The ray of light will come out for \(\theta = 30^\circ\), for \(0 \lt l \lt L\).",
       r"There is an angle for \(l = \frac{L}{2}\) at which the ray of light will come out after two reflections.",
       r"The ray of light will <b>NEVER</b> come out for \(\theta = 60^\circ\), and \(l = \frac{L}{3}\).",
       r"The ray of light will come out for \(\theta = 60^\circ\), and \(0 \lt l \lt \frac{L}{2}\) after six reflections."),
  ["A", "B"], None, multi=True)

at(16)

q(13, "Electric Charges and Fields",
  p(r"Six charges are placed around a regular hexagon of side length \(a\) as shown in the figure. Five of them have charge \(q\), and the remaining one has charge \(x\). The perpendicular from each charge to the nearest hexagon side passes through the center O of the hexagon and is bisected by the side.",
    img(13, 16, (450, 240, 820, 630), "a regular hexagon of side a with six charges placed outside it, each on the perpendicular from the centre O to a side, five of charge q and the one at the bottom of charge x"),
    "Which of the following statement(s) is(are) correct in SI units?"),
  opts(r"When \(x = q\), the magnitude of the electric field at O is zero.",
       r"When \(x = -q\), the magnitude of the electric field at O is \(\frac{q}{6\pi\epsilon_o a^2}\).",
       r"When \(x = 2q\), the potential at O is \(\frac{7q}{4\sqrt{3}\pi\epsilon_o a}\).",
       r"When \(x = -3q\), the potential at O is \(-\frac{3q}{4\sqrt{3}\pi\epsilon_o a}\)."),
  ["A", "B", "C"], None, multi=True)

q(14, "Nuclei",
  p(r"The binding energy of nucleons in a nucleus can be affected by the pairwise Coulomb repulsion. Assume that all nucleons are uniformly distributed inside the nucleus. Let the binding energy of a proton be \(E_b^p\) and the binding energy of a neutron be \(E_b^n\) in the nucleus.",
    "Which of the following statement(s) is(are) correct?"),
  opts(r"\(E_b^p - E_b^n\) is proportional to \(Z(Z-1)\) where \(Z\) is the atomic number of the nucleus.",
       r"\(E_b^p - E_b^n\) is proportional to \(A^{-\frac{1}{3}}\) where \(A\) is the mass number of the nucleus.",
       r"\(E_b^p - E_b^n\) is positive.",
       r"\(E_b^p\) increases if the nucleus undergoes a beta decay emitting a positron."),
  ["A", "B", "D"], None, multi=True)

at(17)

q(15, "Electromagnetic Induction",
  p(r"A small circular loop of area \(A\) and resistance \(R\) is fixed on a horizontal \(xy\)-plane with the center of the loop always on the axis \(\hat{n}\) of a long solenoid. The solenoid has \(m\) turns per unit length and carries current \(I\) counterclockwise as shown in the figure. The magnetic field due to the solenoid is in \(\hat{n}\) direction. List-I gives time dependences of \(\hat{n}\) in terms of a constant angular frequency \(\omega\). List-II gives the torques experienced by the circular loop at time \(t = \frac{\pi}{6\omega}\). Let \(\alpha = \frac{A^2 \mu_0^2 m^2 I^2 \omega}{2R}\).",
    img(15, 17, (530, 640, 780, 900), "a long tilted solenoid with current I counterclockwise, its axis along the unit vector n, passing through a small loop in the horizontal plane, with x, y, z axes"),
    r"<b>List-I</b>",
    r"(I) \(\frac{1}{\sqrt{2}}(\sin\omega t\ \hat{j} + \cos\omega t\ \hat{k})\)",
    r"(II) \(\frac{1}{\sqrt{2}}(\sin\omega t\ \hat{i} + \cos\omega t\ \hat{j})\)",
    r"(III) \(\frac{1}{\sqrt{2}}(\sin\omega t\ \hat{i} + \cos\omega t\ \hat{k})\)",
    r"(IV) \(\frac{1}{\sqrt{2}}(\cos\omega t\ \hat{j} + \sin\omega t\ \hat{k})\)",
    r"<b>List-II</b>",
    r"(P) 0",
    r"(Q) \(-\frac{\alpha}{4}\hat{i}\)",
    r"(R) \(\frac{3\alpha}{4}\hat{i}\)",
    r"(S) \(\frac{\alpha}{4}\hat{j}\)",
    r"(T) \(-\frac{3\alpha}{4}\hat{i}\)",
    "Which one of the following options is correct?"),
  opts(r"I \(\rightarrow\) Q, II \(\rightarrow\) P, III \(\rightarrow\) S, IV \(\rightarrow\) T",
       r"I \(\rightarrow\) S, II \(\rightarrow\) T, III \(\rightarrow\) Q, IV \(\rightarrow\) P",
       r"I \(\rightarrow\) Q, II \(\rightarrow\) P, III \(\rightarrow\) S, IV \(\rightarrow\) R",
       r"I \(\rightarrow\) T, II \(\rightarrow\) Q, III \(\rightarrow\) P, IV \(\rightarrow\) R"),
  ["C"], None)

at(18)

q(16, "Motion in a Plane",
  p(r"List I describes four systems, each with two particles \(A\) and \(B\) in relative motion as shown in figures. List II gives possible magnitudes of their relative velocities (in \(m\ s^{-1}\)) at time \(t = \frac{\pi}{3}\) \(s\).",
    r"<b>List-I</b>",
    r"(I) \(A\) and \(B\) are moving on a horizontal circle of radius 1 \(m\) with uniform angular speed \(\omega = 1\ rad\ s^{-1}\). The initial angular positions of \(A\) and \(B\) at time \(t = 0\) are \(\theta = 0\) and \(\theta = \frac{\pi}{2}\), respectively.",
    img(16, 18, (390, 290, 600, 480), "a circle of radius 1 m with particle A at angle 0 on the x axis moving upward and particle B at angle 90 degrees on the y axis moving to the left"),
    r"(II) Projectiles \(A\) and \(B\) are fired (in the same vertical plane) at \(t = 0\) and \(t = 0.1\ s\) respectively, with the same speed \(v = \frac{5\pi}{\sqrt{2}}\ m\ s^{-1}\) and at \(45^\circ\) from the horizontal plane. The initial separation between \(A\) and \(B\) is large enough so that they do not collide. (\(g = 10\ m\ s^{-2}\)).",
    img(16, 18, (350, 610, 610, 745), "two projectiles A (fired at t = 0, left) and B (fired at t = 0.1 s, right) each at 45 degrees from the horizontal"),
    r"(III) Two harmonic oscillators \(A\) and \(B\) moving in the \(x\) direction according to \(x_A = x_0 \sin\frac{t}{t_0}\) and \(x_B = x_0\sin\left(\frac{t}{t_0} + \frac{\pi}{2}\right)\) respectively, starting from \(t = 0\). Take \(x_0 = 1\ m,\ t_0 = 1\ s\).",
    img(16, 18, (390, 845, 700, 1000), "two spring-mass oscillators A and B moving along the x direction with x_A = x0 sin(t/t0) and x_B = x0 sin(t/t0 + pi/2)"),
    r"(IV) Particle \(A\) is rotating in a horizontal circular path of radius 1 \(m\) on the \(xy\) plane, with constant angular speed \(\omega = 1\ rad\ s^{-1}\). Particle \(B\) is moving up at a constant speed 3 \(m\ s^{-1}\) in the vertical direction as shown in the figure. (Ignore gravity.)",
    img(16, 18, (300, 1130, 570, 1310), "particle A moving on a horizontal circle in the xy plane and particle B moving vertically upward at 3 m/s"),
    r"<b>List-II</b>",
    r"(P) \(\frac{\sqrt{3}+1}{2}\)",
    r"(Q) \(\frac{(\sqrt{3}-1)}{\sqrt{2}}\)",
    r"(R) \(\sqrt{10}\)",
    r"(S) \(\sqrt{2}\)",
    r"(T) \(\sqrt{25\pi^2 + 1}\)",
    "Which one of the following options is correct?"),
  opts(r"I \(\rightarrow\) R, II \(\rightarrow\) T, III \(\rightarrow\) P, IV \(\rightarrow\) S",
       r"I \(\rightarrow\) S, II \(\rightarrow\) P, III \(\rightarrow\) Q, IV \(\rightarrow\) R",
       r"I \(\rightarrow\) S, II \(\rightarrow\) T, III \(\rightarrow\) P, IV \(\rightarrow\) R",
       r"I \(\rightarrow\) T, II \(\rightarrow\) P, III \(\rightarrow\) R, IV \(\rightarrow\) S"),
  ["C"], None)

at(19)

q(17, "Thermodynamics",
  p(r"List I describes thermodynamic processes in four different systems. List II gives the magnitudes (either exactly or as a close approximation) of possible changes in the internal energy of the system due to the process.",
    r"<b>List-I</b>",
    r"(I) \(10^{-3}\ kg\) of water at \(100^\circ C\) is converted to steam at the same temperature, at a pressure of \(10^5\ Pa\). The volume of the system changes from \(10^{-6}\ m^3\) to \(10^{-3}\ m^3\) in the process. Latent heat of water = 2250 \(kJ/kg\).",
    r"(II) 0.2 moles of a rigid diatomic ideal gas with volume \(V\) at temperature 500 \(K\) undergoes an isobaric expansion to volume \(3V\). Assume \(R = 8.0\ J\ mol^{-1}K^{-1}\).",
    r"(III) One mole of a monatomic ideal gas is compressed adiabatically from volume \(V = \frac{1}{3}\ m^3\) and pressure 2 \(kPa\) to volume \(\frac{V}{8}\).",
    r"(IV) Three moles of a diatomic ideal gas whose molecules can vibrate, is given 9 \(kJ\) of heat and undergoes isobaric expansion.",
    r"<b>List-II</b>",
    r"(P) 2 \(kJ\)",
    r"(Q) 7 \(kJ\)",
    r"(R) 4 \(kJ\)",
    r"(S) 5 \(kJ\)",
    r"(T) 3 \(kJ\)",
    "Which one of the following options is correct?"),
  opts(r"I \(\rightarrow\) T, II \(\rightarrow\) R, III \(\rightarrow\) S, IV \(\rightarrow\) Q,",
       r"I \(\rightarrow\) S, II \(\rightarrow\) P, III \(\rightarrow\) T, IV \(\rightarrow\) P,",
       r"I \(\rightarrow\) P, II \(\rightarrow\) R, III \(\rightarrow\) T, IV \(\rightarrow\) Q.",
       r"I \(\rightarrow\) Q, II \(\rightarrow\) R, III \(\rightarrow\) S, IV \(\rightarrow\) T,"),
  ["C"], None)

at(20)

q(18, "Ray Optics and Optical Instruments",
  p(r"List I contains four combinations of two lenses (1 and 2) whose focal lengths (in \(cm\)) are indicated in the figures. In all cases, the object is placed 20 \(cm\) from the first lens on the left, and the distance between the two lenses is 5 \(cm\). List II contains the positions of the final images.",
    r"<b>List-I</b>",
    r"(I)",
    img(18, 20, (290, 270, 520, 410), "an object 20 cm left of lens 1 (f = +10) with lens 2 (f = +15) 5 cm further right"),
    r"(II)",
    img(18, 20, (290, 450, 520, 580), "an object 20 cm left of lens 1 (f = +10) with lens 2 (f = -10) 5 cm further right"),
    r"(III)",
    img(18, 20, (290, 665, 520, 815), "an object 20 cm left of lens 1 (f = +10) with lens 2 (f = -20) 5 cm further right"),
    r"(IV)",
    img(18, 20, (290, 945, 520, 1080), "an object 20 cm left of lens 1 (f = -20) with lens 2 (f = +10) 5 cm further right"),
    r"<b>List-II</b>",
    r"(P) Final image is formed at 7.5 \(cm\) on the right side of lens 2.",
    r"(Q) Final image is formed at 60.0 \(cm\) on the right side of lens 2.",
    r"(R) Final image is formed at 30.0 \(cm\) on the left side of lens 2.",
    r"(S) Final image is formed at 6.0 \(cm\) on the right side of lens 2.",
    r"(T) Final image is formed at 30.0 cm on the right side of lens 2.",
    "Which one of the following options is correct?"),
  opts(r"(I) \(\rightarrow\) P; (II) \(\rightarrow\) R; (III) \(\rightarrow\) Q; (IV) \(\rightarrow\) T",
       r"(I) \(\rightarrow\) Q; (II) \(\rightarrow\) P; (III) \(\rightarrow\) T; (IV) \(\rightarrow\) S",
       r"(I) \(\rightarrow\) P; (II) \(\rightarrow\) T; (III) \(\rightarrow\) R; (IV) \(\rightarrow\) Q",
       r"(I) \(\rightarrow\) T; (II) \(\rightarrow\) S; (III) \(\rightarrow\) Q; (IV) \(\rightarrow\) R"),
  ["A"], None)

paper.save()
