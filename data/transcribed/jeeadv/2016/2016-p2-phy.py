"""JEE Advanced 2016 Paper 2, Physics (Q1 - Q18 as printed), from the official paper with answers printed under each question."""
from transcribe.kit import Paper, opts, p

paper = Paper("2016-p2-phy")
q, img, at = paper.q, paper.img, paper.at

at(1)

q(1, "Nuclei",
  p(r"The electrostatic energy of \(Z\) protons uniformly distributed throughout a spherical nucleus of radius \(R\) is given by",
    r"\[E = \frac{3}{5}\frac{Z(Z-1)e^2}{4\pi\varepsilon_0 R}\]",
    r"The measured masses of the neutron, \({}^{1}_{1}\mathrm{H}\), \({}^{15}_{7}\mathrm{N}\) and \({}^{15}_{8}\mathrm{O}\) are 1.008665 u, 1.007825 u, 15.000109 u and 15.003065 u, respectively. Given that the radii of both the \({}^{15}_{7}\mathrm{N}\) and \({}^{15}_{8}\mathrm{O}\) nuclei are same, 1 u = 931.5 MeV/\(c^2\) (\(c\) is the speed of light) and \(e^2/(4\pi\varepsilon_0) = 1.44\) MeV fm. Assuming that the difference between the binding energies of \({}^{15}_{7}\mathrm{N}\) and \({}^{15}_{8}\mathrm{O}\) is purely due to the electrostatic energy, the radius of either of the nuclei is",
    r"(1 fm = \(10^{-15}\) m)"),
  opts("2.85 fm", "3.03 fm", "3.42 fm", "3.80 fm"),
  ["C"], None)

q(2, "Nuclei",
  p("An accident in a nuclear laboratory resulted in deposition of a certain amount of radioactive material of half-life 18 days inside the laboratory. Tests revealed that the radiation was 64 times more than the permissible level required for safe operation of the laboratory. What is the minimum number of days after which the laboratory can be considered safe for use?"),
  opts("64", "90", "108", "120"),
  ["C"], None)

at(2)

q(3, "Thermodynamics",
  p(r"A gas is enclosed in a cylinder with a movable frictionless piston. Its initial thermodynamic state at pressure \(P_i = 10^5\) Pa and volume \(V_i = 10^{-3}\) m<sup>3</sup> changes to a final state at \(P_f = (1/32)\times 10^5\) Pa and \(V_f = 8\times 10^{-3}\) m<sup>3</sup> in an adiabatic quasi-static process, such that \(P^3V^5\) = constant. Consider another thermodynamic process that brings the system from the same initial state to the same final state in two steps: an isobaric expansion at \(P_i\) followed by an isochoric (isovolumetric) process at volume \(V_f\). The amount of heat supplied to the system in the two-step process is approximately"),
  opts("112 J", "294 J", "588 J", "813 J"),
  ["C"], None)

q(4, "Thermal Properties of Matter",
  p(r"The ends Q and R of two thin wires, PQ and RS, are soldered (joined) together. Initially each of the wires has a length of 1 m at 10 &deg;C. Now the end P is maintained at 10 &deg;C, while the end S is heated and maintained at 400 &deg;C. The system is thermally insulated from its surroundings. If the thermal conductivity of wire PQ is twice that of the wire RS and the coefficient of linear thermal expansion of PQ is \(1.2\times 10^{-5}\ \mathrm{K^{-1}}\), the change in length of the wire PQ is"),
  opts("0.78 mm", "0.90 mm", "1.56 mm", "2.34 mm"),
  ["A"], None)

at(3)

q(5, "Ray Optics and Optical Instruments",
  p(r"A small object is placed 50 cm to the left of a thin convex lens of focal length 30 cm. A convex spherical mirror of radius of curvature 100 cm is placed to the right of the lens at a distance of 50 cm. The mirror is tilted such that the axis of the mirror is at an angle \(\theta = 30^\circ\) to the axis of the lens, as shown in the figure.",
    img(5, 3, (150, 225, 1030, 600), "an object at (-50, 0) to the left of a convex lens of focal length 30 cm at the origin; a convex mirror of radius 100 cm, 50 cm to the right of the lens, tilted so its axis makes angle theta = 30 degrees with the lens axis (x-axis); the centre of curvature of the mirror is marked at (50 + 50 root 3, -50)"),
    r"If the origin of the coordinate system is taken to be at the centre of the lens, the coordinates (in cm) of the point \((x, y)\) at which the image is formed are"),
  opts(r"\((0, 0)\)", r"\((50 - 25\sqrt{3},\ 25)\)", r"\((25,\ 25\sqrt{3})\)", r"\((125/3,\ 25/\sqrt{3})\)"),
  ["C"], None)

at(4)

q(6, "Experimental Skills",
  p(r"There are two Vernier calipers both of which have 1 cm divided into 10 equal divisions on the main scale. The Vernier scale of one of the calipers (\(C_1\)) has 10 equal divisions that correspond to 9 main scale divisions. The Vernier scale of the other caliper (\(C_2\)) has 10 equal divisions that correspond to 11 main scale divisions. The readings of the two calipers are shown in the figure. The measured values (in cm) by calipers \(C_1\) and \(C_2\), respectively, are",
    img(6, 4, (350, 265, 940, 720), "two Vernier caliper readings, C1 and C2, each showing a main scale marked 2, 3, 4 and a Vernier scale marked 0, 5, 10")),
  opts("2.85 and 2.82", "2.87 and 2.83", "2.87 and 2.86", "2.87 and 2.87"),
  ["B"], None)

at(5)

q(7, "System of Particles and Rotational Motion",
  p(r"Two thin circular discs of mass \(m\) and \(4m\), having radii of \(a\) and \(2a\), respectively, are rigidly fixed by a massless, rigid rod of length \(l = \sqrt{24}\,a\) through their centers. This assembly is laid on a firm and flat surface, and set rolling without slipping on the surface so that the angular speed about the axis of the rod is \(\omega\). The angular momentum of the entire assembly about the point 'O' is \(\vec{L}\) (see the figure). Which of the following statement(s) is(are) true?",
    img(7, 5, (300, 810, 930, 1100), "two discs of mass m (radius a) and 4m (radius 2a) joined by a rod of length l, rolling on a flat surface; the point O on the surface and the vertical z-axis are shown, with the distance from O to the centre of the small disc and from there to the centre of the large disc each marked l")),
  opts(r"The center of mass of the assembly rotates about the \(z\)-axis with an angular speed of \(\omega/5\)",
       r"The magnitude of angular momentum of center of mass of the assembly about the point O is \(81\,ma^2\omega\)",
       r"The magnitude of angular momentum of the assembly about its center of mass is \(17\,ma^2\omega/2\)",
       r"The magnitude of the \(z\)-component of \(\vec{L}\) is \(55\,ma^2\omega\)"),
  ["A", "C"], None, multi=True,
  note="The printed answer reads \"(A) OR (A) and (C)\": the official key accepted either (A) alone or (A) and (C). Both A and C are listed as correct; a student answering (A) alone would be marked wrong, so decide which to keep.", status="NEEDS_REVIEW")

at(6)

q(8, "Dual Nature of Radiation and Matter",
  p(r"Light of wavelength \(\lambda_{ph}\) falls on a cathode plate inside a vacuum tube as shown in the figure. The work function of the cathode surface is \(\phi\) and the anode is a wire mesh of conducting material kept at a distance \(d\) from the cathode. A potential difference \(V\) is maintained between the electrodes. If the minimum de Broglie wavelength of the electrons passing through the anode is \(\lambda_e\), which of the following statement(s) is(are) true?",
    img(8, 6, (320, 250, 910, 580), "a vacuum tube with a cathode plate on the left struck by light and a wire-mesh anode on the right at distance d; electrons pass through the anode; a battery of potential difference V is connected across the plates")),
  opts(r"\(\lambda_e\) decreases with increase in \(\phi\) and \(\lambda_{ph}\)",
       r"\(\lambda_e\) is approximately halved, if \(d\) is doubled",
       r"For large potential difference (\(V \gg \phi/e\)), \(\lambda_e\) is approximately halved if \(V\) is made four times",
       r"\(\lambda_e\) increases at the same rate as \(\lambda_{ph}\) for \(\lambda_{ph} \lt hc/\phi\)"),
  ["C"], None, multi=True)

at(7)

q(9, "Experimental Skills",
  p(r"In an experiment to determine the acceleration due to gravity \(g\), the formula used for the time period of a periodic motion is \(T = 2\pi\sqrt{\frac{7(R-r)}{5g}}\). The values of \(R\) and \(r\) are measured to be \((60 \pm 1)\) mm and \((10 \pm 1)\) mm, respectively. In five successive measurements, the time period is found to be 0.52 s, 0.56 s, 0.57 s, 0.54 s and 0.59 s. The least count of the watch used for the measurement of time period is 0.01 s. Which of the following statement(s) is(are) true?"),
  opts(r"The error in the measurement of \(r\) is 10%",
       r"The error in the measurement of \(T\) is 3.57%",
       r"The error in the measurement of \(T\) is 2%",
       r"The error in the determined value of \(g\) is 11%"),
  ["A", "B", "D"], None, multi=True)

q(10, "Moving Charges and Magnetism",
  p(r"Consider two identical galvanometers and two identical resistors with resistance \(R\). If the internal resistance of the galvanometers \(R_C \lt R/2\), which of the following statement(s) about any one of the galvanometers is(are) true?"),
  opts("The maximum voltage range is obtained when all the components are connected in series",
       "The maximum voltage range is obtained when the two resistors and one galvanometer are connected in series, and the second galvanometer is connected in parallel to the first galvanometer",
       "The maximum current range is obtained when all the components are connected in parallel",
       "The maximum current range is obtained when the two galvanometers are connected in series and the combination is connected in parallel with both the resistors"),
  ["B", "C"], None, multi=True)

at(8)

q(11, "Current Electricity",
  p(r"In the circuit shown below, the key is pressed at time \(t = 0\). Which of the following statement(s) is(are) true?",
    img(11, 8, (470, 150, 790, 445), "a bridge circuit: a 40 microfarad capacitor and a 25 kilo-ohm resistor on the upper arms, a 50 kilo-ohm resistor and a 20 microfarad capacitor on the lower arms, a voltmeter V between the left-right junctions, an ammeter A, a key and a 5 V battery")),
  opts(r"The voltmeter displays \(-5\) V as soon as the key is pressed, and displays \(+5\) V after a long time",
       r"The voltmeter will display 0 V at time \(t = \ln 2\) seconds",
       r"The current in the ammeter becomes \(1/e\) of the initial value after 1 second",
       "The current in the ammeter becomes zero after a long time"),
  ["A", "B", "C", "D"], None, multi=True)

q(12, "Oscillations",
  p(r"A block with mass \(M\) is connected by a massless spring with stiffness constant \(k\) to a rigid wall and moves without friction on a horizontal surface. The block oscillates with small amplitude \(A\) about an equilibrium position \(x_0\). Consider two cases: (i) when the block is at \(x_0\); and (ii) when the block is at \(x = x_0 + A\). In both the cases, a particle with mass \(m\ (\lt M)\) is softly placed on the block after which they stick to each other. Which of the following statement(s) is(are) true about the motion after the mass \(m\) is placed on the mass \(M\)?"),
  opts(r"The amplitude of oscillation in the first case changes by a factor of \(\sqrt{\frac{M}{m+M}}\), whereas in the second case it remains unchanged",
       "The final time period of oscillation in both the cases is same",
       "The total energy decreases in both the cases",
       r"The instantaneous speed at \(x_0\) of the combined masses decreases in both the cases"),
  ["A", "B", "D"], None, multi=True)

at(9)

q(13, "Wave Optics",
  p(r"While conducting the Young's double slit experiment, a student replaced the two slits with a large opaque plate in the \(x\)-\(y\) plane containing two small holes that act as two coherent point sources (\(S_1, S_2\)) emitting light of wavelength 600 nm. The student mistakenly placed the screen parallel to the \(x\)-\(z\) plane (for \(z \gt 0\)) at a distance \(D = 3\) m from the mid-point of \(S_1S_2\), as shown schematically in the figure. The distance between the sources \(d = 0.6003\) mm. The origin O is at the intersection of the screen and the line joining \(S_1S_2\). Which of the following is(are) true of the intensity pattern on the screen?",
    img(13, 9, (260, 320, 940, 610), "two point sources S1 and S2 separated by d in the x-y plane, a screen at distance D from their mid-point parallel to the x-z plane, with origin O where the line S1S2 meets the screen")),
  opts(r"Straight bright and dark bands parallel to the \(x\)-axis",
       "The region very close to the point O will be dark",
       r"Hyperbolic bright and dark bands with foci symmetrically placed about O in the \(x\)-direction",
       "Semi circular bright and dark bands centered at point O"),
  ["B", "D"], None, multi=True)

at(10)

q(14, "Electromagnetic Induction",
  p(r"A rigid wire loop of square shape having side of length \(L\) and resistance \(R\) is moving along the \(x\)-axis with a constant velocity \(v_0\) in the plane of the paper. At \(t = 0\), the right edge of the loop enters a region of length \(3L\) where there is a uniform magnetic field \(B_0\) into the plane of the paper, as shown in the figure. For sufficiently large \(v_0\), the loop eventually crosses the region. Let \(x\) be the location of the right edge of the loop. Let \(v(x)\), \(I(x)\) and \(F(x)\) represent the velocity of the loop, current in the loop, and force on the loop, respectively, as a function of \(x\). Counter-clockwise current is taken as positive.",
    img(14, 10, (170, 320, 930, 625), "a square loop of side L and resistance R moving with velocity v0 along the x-axis towards a region of length 3L, from x = 0 to x = 3L, with magnetic field into the page; the x-axis is marked 0, L, 2L, 3L, 4L, and the loop is shown before, inside and after the region"),
    r"Which of the following schematic plot(s) is(are) correct? (Ignore gravity)"),
  opts(img(14, 10, (240, 765, 600, 990), "plot of v(x) against x: decreases from v0 at x = 0 to x = L, constant from L to 3L, decreases again from 3L to 4L"),
       img(14, 10, (700, 675, 1100, 990), "plot of I(x) against x: positive and decreasing from x = 0 to L, zero from L to 3L, negative from 3L to 4L, starting at a large negative value and rising towards zero"),
       img(14, 10, (240, 1090, 600, 1330), "plot of I(x) against x: positive, decreasing from x = 0 to L, zero from L to 3L, positive and decreasing from 3L to 4L"),
       img(14, 10, (700, 1005, 1100, 1330), "plot of F(x) against x: negative, rising from a negative value at x = 0 to x = L, zero from L to 3L, positive decreasing from 3L to 4L")),
  ["A", "B"], None, multi=True)

at(12)

PARA1 = (r"A frame of reference that is accelerated with respect to an inertial frame of reference is called a non-inertial frame of reference. A coordinate system fixed on a circular disc rotating about a fixed axis with a constant angular velocity \(\omega\) is an example of a non-inertial frame of reference.",
         r"The relationship between the force \(\vec{F}_{rot}\) experienced by a particle of mass \(m\) moving on the rotating disc and the force \(\vec{F}_{in}\) experienced by the particle in an inertial frame of reference is",
         r"\[\vec{F}_{rot} = \vec{F}_{in} + 2m(\vec{v}_{rot}\times\vec{\omega}) + m(\vec{\omega}\times\vec{r})\times\vec{\omega},\]",
         r"where \(\vec{v}_{rot}\) is the velocity of the particle in the rotating frame of reference and \(\vec{r}\) is the position vector of the particle with respect to the centre of the disc.",
         r"Now consider a smooth slot along a diameter of a disc of radius \(R\) rotating counter-clockwise with a constant angular speed \(\omega\) about its vertical axis through its center. We assign a coordinate system with the origin at the center of the disc, the \(x\)-axis along the slot, the \(y\)-axis perpendicular to the slot and the \(z\)-axis along the rotation axis (\(\vec{\omega} = \omega\hat{k}\)). A small block of mass \(m\) is gently placed in the slot at \(\vec{r} = (R/2)\hat{i}\) at \(t = 0\) and is constrained to move only along the slot.")
FIG1 = "a disc of radius R rotating counter-clockwise with angular speed omega about its vertical axis, with a smooth slot along a diameter and a block of mass m placed in the slot at distance R/2 from the centre"

q(15, "Laws of Motion",
  p(*PARA1, img(15, 12, (330, 690, 900, 1030), FIG1),
    r"The distance \(r\) of the block at time \(t\) is"),
  opts(r"\(\frac{R}{4}\left(e^{\omega t} + e^{-\omega t}\right)\)",
       r"\(\frac{R}{2}\cos\omega t\)",
       r"\(\frac{R}{4}\left(e^{2\omega t} + e^{-2\omega t}\right)\)",
       r"\(\frac{R}{2}\cos 2\omega t\)"),
  ["A"], None)

q(16, "Laws of Motion",
  p(*PARA1, img(16, 12, (330, 690, 900, 1030), FIG1),
    r"The net reaction of the disc on the block is"),
  opts(r"\(\frac{1}{2}m\omega^2R\left(e^{2\omega t} - e^{-2\omega t}\right)\hat{j} + mg\hat{k}\)",
       r"\(\frac{1}{2}m\omega^2R\left(e^{\omega t} - e^{-\omega t}\right)\hat{j} + mg\hat{k}\)",
       r"\(-m\omega^2R\cos\omega t\,\hat{j} - mg\hat{k}\)",
       r"\(m\omega^2R\sin\omega t\,\hat{j} - mg\hat{k}\)"),
  ["B"], None)

at(13)

PARA2 = (r"Consider an evacuated cylindrical chamber of height \(h\) having rigid conducting plates at the ends and an insulating curved surface as shown in the figure. A number of spherical balls made of a light weight and soft material and coated with a conducting material are placed on the bottom plate. The balls have a radius \(r \ll h\). Now a high voltage source (HV) is connected across the conducting plates such that the bottom plate is at \(+V_0\) and the top plate at \(-V_0\). Due to their conducting surface, the balls will get charged, will become equipotential with the plate and are repelled by it. The balls will eventually collide with the top plate, where the coefficient of restitution can be taken to be zero due to the soft nature of the material of the balls. The electric field in the chamber can be considered to be that of a parallel plate capacitor. Assume that there are no collisions between the balls and the interaction between them is negligible. (Ignore gravity)",)
FIG2 = "an evacuated cylindrical chamber with conducting plates at the top and bottom and many small balls resting on the bottom plate; a high voltage source HV is connected across the plates through an ammeter A, with the top plate connected to the negative terminal and the bottom plate to the positive terminal"

q(17, "Electrostatic Potential and Capacitance",
  p(*PARA2, img(17, 13, (410, 500, 800, 760), FIG2),
    "Which one of the following statements is correct?"),
  opts("The balls will stick to the top plate and remain there",
       "The balls will bounce back to the bottom plate carrying the same charge they went up with",
       "The balls will bounce back to the bottom plate carrying the opposite charge they went up with",
       "The balls will execute simple harmonic motion between the two plates"),
  ["C"], None)

q(18, "Electrostatic Potential and Capacitance",
  p(*PARA2, img(18, 13, (410, 500, 800, 760), FIG2),
    "The average current in the steady state registered by the ammeter in the circuit will be"),
  opts("zero", r"proportional to the potential \(V_0\)", r"proportional to \(V_0^{1/2}\)", r"proportional to \(V_0^2\)"),
  ["D"], None)

paper.save()
