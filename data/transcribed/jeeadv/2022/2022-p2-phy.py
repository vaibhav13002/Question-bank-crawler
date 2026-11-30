"""JEE Advanced 2022 Paper 2, Physics (Q1 - Q18 as printed), from the official question paper; answers from Resonance's answer key."""
from transcribe.kit import Paper, opts, p

paper = Paper("2022-p2-phy")
q, img, at = paper.q, paper.img, paper.at

def N(v):
    return {"value": v, "tolerance": 0}

at(9)

q(1, "Work, Energy and Power",
  p(r"A particle of mass 1 kg is subjected to a force which depends on the position as \(\vec{F} = -k(x\,\hat{i} + y\,\hat{j})\) kg m s<sup>&minus;2</sup> with \(k = 1\) kg s<sup>&minus;2</sup>. At time \(t = 0\), the particle's position \(\vec{r} = \left(\frac{1}{\sqrt{2}}\hat{i} + \sqrt{2}\hat{j}\right)\) m and its velocity \(\vec{v} = \left(-\sqrt{2}\hat{i} + \sqrt{2}\hat{j} + \frac{2}{\pi}\hat{k}\right)\) m s<sup>&minus;1</sup>. Let \(v_x\) and \(v_y\) denote the \(x\) and the \(y\) components of the particle's velocity, respectively. Ignore gravity. When \(z = 0.5\) m, the value of \((x v_y - y v_x)\) is ____ m<sup>2</sup>s<sup>&minus;1</sup>."),
  [], N(3), None)

q(2, "Nuclei",
  p(r"In a radioactive decay chain reaction, \(^{230}_{90}\mathrm{Th}\) nucleus decays into \(^{214}_{84}\mathrm{Po}\) nucleus. The ratio of the number of \(\alpha\) to number of \(\beta^-\) particles emitted in this process is ____."),
  [], N(2), None)

q(3, "Current Electricity",
  p(r"Two resistances \(R_1 = X\ \Omega\) and \(R_2 = 1\ \Omega\) are connected to a wire \(AB\) of uniform resistivity, as shown in the figure. The radius of the wire varies linearly along its axis from 0.2 mm at \(A\) to 1 mm at \(B\). A galvanometer (G) connected to the center of the wire, 50 cm from each end along its axis, shows zero deflection when \(A\) and \(B\) are connected to a battery. The value of \(X\) is ____.",
    img(3, 9, (290, 1005, 900, 1385), "a wire AB tapering from thin end A to thick end B, with resistance R1 from A and R2 from B meeting at the top, a galvanometer G joining that junction to the middle of the wire, and a battery connected across A and B")),
  [], N(5), None)

at(10)

q(4, "Units and Measurement",
  p(r"In a particular system of units, a physical quantity can be expressed in terms of the electric charge \(e\), electron mass \(m_e\), Planck's constant \(h\), and Coulomb's constant \(k = \frac{1}{4\pi\epsilon_0}\), where \(\epsilon_0\) is the permittivity of vacuum. In terms of these physical constants, the dimension of the magnetic field is \([B] = [e]^\alpha [m_e]^\beta [h]^\gamma [k]^\delta\). The value of \(\alpha + \beta + \gamma + \delta\) is ____."),
  [], N(4), None)

q(5, "Ray Optics and Optical Instruments",
  p(r"Consider a configuration of \(n\) identical units, each consisting of three layers. The first layer is a column of air of height \(h = \frac{1}{3}\) cm, and the second and third layers are of equal thickness \(d = \frac{\sqrt{3}-1}{2}\) cm, and refractive indices \(\mu_1 = \sqrt{\frac{3}{2}}\) and \(\mu_2 = \sqrt{3}\), respectively. A light source O is placed on the top of the first unit, as shown in the figure. A ray of light from O is incident on the second layer of the first unit at an angle of \(\theta = 60^\circ\) to the normal. For a specific value of \(n\), the ray of light emerges from the bottom of the configuration at a distance \(l = \frac{8}{\sqrt{3}}\) cm, as shown in the figure. The value of \(n\) is ____.",
    img(5, 10, (350, 565, 950, 885), "a stack of n identical units, each an air layer of height h followed by layers of index mu1 (thickness d) and mu2; a source O at the top left sends a ray at angle theta to the normal, which emerges at the bottom a distance l from the vertical through O")),
  [], N(4), None)

q(6, "Electric Charges and Fields",
  p(r"A charge \(q\) is surrounded by a closed surface consisting of an inverted cone of height \(h\) and base radius \(R\), and a hemisphere of radius \(R\) as shown in the figure. The electric flux through the conical surface is \(\frac{nq}{6\epsilon_0}\) (in SI units). The value of \(n\) is ____.",
    img(6, 10, (480, 1100, 770, 1445), "a hemisphere of radius R sitting on the circular base of an inverted cone of height h, with the charge q at the centre of the common base")),
  [], N(3), None)

at(11)

q(7, "Oscillations",
  p(r"On a frictionless horizontal plane, a bob of mass \(m = 0.1\) kg is attached to a spring with natural length \(l_0 = 0.1\) m. The spring constant is \(k_1 = 0.009\) Nm<sup>&minus;1</sup> when the length of the spring \(l \gt l_0\) and is \(k_2 = 0.016\) Nm<sup>&minus;1</sup> when \(l \lt l_0\). Initially the bob is released from \(l = 0.15\) m. Assume that Hooke's law remains valid throughout the motion. If the time period of the full oscillation is \(T = (n\pi)\) s, then the integer closest to \(n\) is ____."),
  [], N(6), None)

q(8, "Ray Optics and Optical Instruments",
  p(r"An object and a concave mirror of focal length \(f = 10\) cm both move along the principal axis of the mirror with constant speeds. The object moves with speed \(V_0 = 15\) cm s<sup>&minus;1</sup> towards the mirror with respect to a laboratory frame. The distance between the object and the mirror at a given moment is denoted by \(u\). When \(u = 30\) cm, the speed of the mirror \(V_m\) is such that the image is instantaneously at rest with respect to the laboratory frame, and the object forms a real image. The magnitude of \(V_m\) is ____ cm s<sup>&minus;1</sup>.",
    img(8, 11, (440, 540, 830, 850), "an object on the principal axis moving with speed V0 towards a concave mirror, at distance u from it; the mirror moves with speed Vm")),
  [], N(3), None)

at(12)

q(9, "Electric Charges and Fields",
  p(r"In the figure, the inner (shaded) region \(A\) represents a sphere of radius \(r_A = 1\), within which the electrostatic charge density varies with the radial distance \(r\) from the center as \(\rho_A = kr\), where \(k\) is positive. In the spherical shell \(B\) of outer radius \(r_B\), the electrostatic charge density varies as \(\rho_B = \frac{2k}{r}\). Assume that dimensions are taken care of. All physical quantities are in their SI units.",
    img(9, 12, (520, 950, 760, 1180), "concentric circles: an inner shaded sphere A of radius r_A and a surrounding spherical shell B of outer radius r_B"),
    "Which of the following statement(s) is(are) correct?"),
  opts(r"If \(r_B = \sqrt{\frac{3}{2}}\), then the electric field is zero everywhere outside \(B\).",
       r"If \(r_B = \frac{3}{2}\), then the electric potential just outside \(B\) is \(\frac{k}{\epsilon_0}\).",
       r"If \(r_B = 2\), then the total charge of the configuration is \(15\pi k\).",
       r"If \(r_B = \frac{5}{2}\), then the magnitude of the electric field just outside \(B\) is \(\frac{13\pi k}{\epsilon_0}\)."),
  ["B"], None, multi=True)

at(13)

q(10, "Current Electricity",
  p(r"In Circuit-1 and Circuit-2 shown in the figures, \(R_1 = 1\ \Omega\), \(R_2 = 2\ \Omega\) and \(R_3 = 3\ \Omega\). \(P_1\) and \(P_2\) are the power dissipations in Circuit-1 and Circuit-2 when the switches \(S_1\) and \(S_2\) are in open conditions, respectively. \(Q_1\) and \(Q_2\) are the power dissipations in Circuit-1 and Circuit-2 when the switches \(S_1\) and \(S_2\) are in closed conditions, respectively.",
    img(10, 13, (270, 262, 890, 610), "Circuit-1: R1 with switch S1 in parallel, in series with R2 and R3, and a branch with R1/2 in parallel with that, between terminals A and B. Circuit-2: R1, R2, R3 and a branch of switch S2 in series with 2R3, all in parallel between A and B"),
    "Which of the following statement(s) is(are) correct?"),
  opts(r"When a voltage source of 6 V is connected across A and B in both circuits, \(P_1 \lt P_2\).",
       r"When a constant current source of 2 Amp is connected across A and B in both circuits, \(P_1 \gt P_2\).",
       r"When a voltage source of 6 V is connected across A and B in Circuit-1, \(Q_1 \gt P_1\).",
       r"When a constant current source of 2 Amp is connected across A and B in both circuits, \(Q_2 \lt Q_1\)."),
  ["A", "B", "C"], None, multi=True)

q(11, "Thermodynamics",
  p(r"A bubble has surface tension \(S\). The ideal gas inside the bubble has ratio of specific heats \(\gamma = \frac{5}{3}\). The bubble is exposed to the atmosphere and it always retains its spherical shape. When the atmospheric pressure is \(P_{a1}\), the radius of the bubble is found to be \(r_1\) and the temperature of the enclosed gas is \(T_1\). When the atmospheric pressure is \(P_{a2}\), the radius of the bubble and the temperature of the enclosed gas are \(r_2\) and \(T_2\), respectively.",
    "Which of the following statement(s) is(are) correct?"),
  opts(r"If the surface of the bubble is a perfect heat insulator, then \(\left(\frac{r_1}{r_2}\right)^5 = \frac{P_{a2} + \frac{2S}{r_2}}{P_{a1} + \frac{2S}{r_1}}\).",
       r"If the surface of the bubble is a perfect heat insulator, then the total internal energy of the bubble including its surface energy does not change with the external atmospheric pressure.",
       r"If the surface of the bubble is a perfect heat conductor and the change in atmospheric temperature is negligible, then \(\left(\frac{r_1}{r_2}\right)^3 = \frac{P_{a2} + \frac{4S}{r_2}}{P_{a1} + \frac{4S}{r_1}}\).",
       r"If the surface of the bubble is a perfect heat insulator, then \(\left(\frac{T_2}{T_1}\right)^{\frac{5}{2}} = \frac{P_{a2} + \frac{4S}{r_2}}{P_{a1} + \frac{4S}{r_1}}\)."),
  ["C", "D"], None, multi=True)

at(14)

q(12, "Electrostatic Potential and Capacitance",
  p(r"A disk of radius R with uniform positive charge density \(\sigma\) is placed on the \(xy\) plane with its center at the origin. The Coulomb potential along the \(z\)-axis is",
    r"\[V(z) = \frac{\sigma}{2\epsilon_0}\left(\sqrt{R^2 + z^2} - z\right).\]",
    r"A particle of positive charge \(q\) is placed initially at rest at a point on the \(z\) axis with \(z = z_0\) and \(z_0 \gt 0\). In addition to the Coulomb force, the particle experiences a vertical force \(\vec{F} = -c\,\hat{k}\) with \(c \gt 0\). Let \(\beta = \frac{2c\epsilon_0}{q\sigma}\). Which of the following statement(s) is(are) correct?"),
  opts(r"For \(\beta = \frac{1}{4}\) and \(z_0 = \frac{25}{7}R\), the particle reaches the origin.",
       r"For \(\beta = \frac{1}{4}\) and \(z_0 = \frac{3}{7}R\), the particle reaches the origin.",
       r"For \(\beta = \frac{1}{4}\) and \(z_0 = \frac{R}{\sqrt{3}}\), the particle returns back to \(z = z_0\).",
       r"For \(\beta \gt 1\) and \(z_0 \gt 0\), the particle always reaches the origin."),
  ["A", "C", "D"], None, multi=True)

q(13, "Wave Optics",
  p(r"A double slit setup is shown in the figure. One of the slits is in medium 2 of refractive index \(n_2\). The other slit is at the interface of this medium with another medium 1 of refractive index \(n_1 (\neq n_2)\). The line joining the slits is perpendicular to the interface and the distance between the slits is \(d\). The slit widths are much smaller than \(d\). A monochromatic parallel beam of light is incident on the slits from medium 1. A detector is placed in medium 2 at a large distance from the slits, and at an angle \(\theta\) from the line joining them, so that \(\theta\) equals the angle of refraction of the beam. Consider two approximately parallel rays from the slits received by the detector.",
    img(13, 14, (515, 785, 770, 1075), "medium 1 above medium 2 with parallel incident rays from the upper left; two slits a distance d apart along a line perpendicular to the interface, one on the interface and one in medium 2; a detector in medium 2 at angle theta to the line joining the slits"),
    "Which of the following statement(s) is(are) correct?"),
  opts(r"The phase difference between the two rays is independent of \(d\).",
       "The two rays interfere constructively at the detector.",
       r"The phase difference between the two rays depends on \(n_1\) but is independent of \(n_2\).",
       r"The phase difference between the two rays vanishes only for certain values of \(d\) and the angle of incidence of the beam, with \(\theta\) being the corresponding angle of refraction."),
  ["A", "B"], None, multi=True)

at(15)

q(14, "Thermodynamics",
  p(r"In the given \(P\)-\(V\) diagram, a monoatomic gas (\(\gamma = \frac{5}{3}\)) is first compressed adiabatically from state \(A\) to state \(B\). Then it expands isothermally from state \(B\) to state \(C\). [Given: \(\left(\frac{1}{3}\right)^{0.6} \simeq 0.5\), \(\ln 2 \simeq 0.7\)].",
    img(14, 15, (350, 340, 850, 630), "P-V diagram: A at 100 kPa and V = 0.80 m^3; the adiabat rises from A to B at 300 kPa at smaller volume; the isotherm rises further from B to C directly above A; the line C to A is vertical"),
    "Which of the following statement(s) is(are) correct?"),
  opts(r"The magnitude of the total work done in the process \(A \to B \to C\) is 144 kJ.",
       r"The magnitude of the work done in the process \(B \to C\) is 84 kJ.",
       r"The magnitude of the work done in the process \(A \to B\) is 60 kJ.",
       r"The magnitude of the work done in the process \(C \to A\) is zero."),
  ["B", "C", "D"], None, multi=True)

at(17)

q(15, "System of Particles and Rotational Motion",
  p(r"A flat surface of a thin uniform disk \(A\) of radius \(R\) is glued to a horizontal table. Another thin uniform disk \(B\) of mass \(M\) and with the same radius \(R\) rolls without slipping on the circumference of \(A\), as shown in the figure. A flat surface of \(B\) also lies on the plane of the table. The center of mass of \(B\) has fixed angular speed \(\omega\) about the vertical axis passing through the center of \(A\). The angular momentum of \(B\) is \(nM\omega R^2\) with respect to the center of \(A\). Which of the following is the value of \(n\)?",
    img(15, 17, (480, 255, 750, 580), "a fixed disk A with a disk B of the same radius touching it externally; an arrow shows B moving around A")),
  opts("2", "5", r"\(\frac{7}{2}\)", r"\(\frac{9}{2}\)"),
  ["B"], None)

q(16, "Dual Nature of Radiation and Matter",
  p(r"When light of a given wavelength is incident on a metallic surface, the minimum potential needed to stop the emitted photoelectrons is 6.0 V. This potential drops to 0.6 V if another source with wavelength four times that of the first one and intensity half of the first one is used. What are the wavelength of the first source and the work function of the metal, respectively? [Take \(\frac{hc}{e} = 1.24 \times 10^{-6}\) J m C<sup>&minus;1</sup>.]"),
  opts(r"1.72 x 10<sup>&minus;7</sup> m, 1.20 eV", r"1.72 x 10<sup>&minus;7</sup> m, 5.60 eV",
       r"3.78 x 10<sup>&minus;7</sup> m, 5.60 eV", r"3.78 x 10<sup>&minus;7</sup> m, 1.20 eV"),
  ["A"], None)

at(18)

q(17, "Experimental Skills",
  p(r"Area of the cross-section of a wire is measured using a screw gauge. The pitch of the main scale is 0.5 mm. The circular scale has 100 divisions and for one full rotation of the circular scale, the main scale shifts by two divisions. The measured readings are listed below.",
    img(17, 18, (285, 195, 1000, 325), "table of screw gauge readings: arms touching without wire: main scale 0 division, circular scale 4 divisions; Attempt-1 with wire: 4 divisions and 20 divisions; Attempt-2 with wire: 4 divisions and 16 divisions"),
    "What are the diameter and cross-sectional area of the wire measured using the screw gauge?"),
  opts(r"\(2.22 \pm 0.02\) mm, \(\pi(1.23 \pm 0.02)\) mm<sup>2</sup>",
       r"\(2.22 \pm 0.01\) mm, \(\pi(1.23 \pm 0.01)\) mm<sup>2</sup>",
       r"\(2.14 \pm 0.02\) mm, \(\pi(1.14 \pm 0.02)\) mm<sup>2</sup>",
       r"\(2.14 \pm 0.01\) mm, \(\pi(1.14 \pm 0.01)\) mm<sup>2</sup>"),
  ["C"], None)

q(18, "Moving Charges and Magnetism",
  p(r"Which one of the following options represents the magnetic field \(\vec{B}\) at O due to the current flowing in the given wire segments lying on the \(xy\) plane?",
    img(18, 18, (400, 630, 910, 880), "a wire carrying current I: a vertical segment of length L going up, a horizontal segment of length L/2, a semicircular arc of radius L/2 centred at O, then an arc of radius L/4 and a vertical segment of length 3L/4 going down; axes i, j and k shown")),
  opts(r"\(\vec{B} = \frac{-\mu_0 I}{L}\left(\frac{3}{2} + \frac{1}{4\sqrt{2}\pi}\right)\hat{k}\)",
       r"\(\vec{B} = -\frac{\mu_0 I}{L}\left(\frac{3}{2} + \frac{1}{2\sqrt{2}\pi}\right)\hat{k}\)",
       r"\(\vec{B} = \frac{-\mu_0 I}{L}\left(1 + \frac{1}{4\sqrt{2}\pi}\right)\hat{k}\)",
       r"\(\vec{B} = \frac{-\mu_0 I}{L}\left(1 + \frac{1}{4\pi}\right)\hat{k}\)"),
  ["C"], None)

paper.save()
