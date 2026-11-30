"""JEE Advanced 2008 Paper 2, Physics (Q23 - Q44 as printed), from the official archived paper (official answers printed under each question).

Skipped (matrix-match grid, no options): Q42, Q43, Q44.
"""
from transcribe.kit import Paper, opts, p
paper = Paper("2008-p2-phy")
q, img, at = paper.q, paper.img, paper.at

STMT = opts(r"STATEMENT-1 is True, STATEMENT-2 is True; STATEMENT-2 is a correct explanation for STATEMENT-1",
            r"STATEMENT-1 is True, STATEMENT-2 is True; STATEMENT-2 is NOT a correct explanation for STATEMENT-1",
            r"STATEMENT-1 is True, STATEMENT-2 is False",
            r"STATEMENT-1 is False, STATEMENT-2 is True")

at(8)

q(23, "Electrostatic Potential and Capacitance",
  p(r"Consider a system of three charges \(\frac{q}{3}\), \(\frac{q}{3}\) and \(-\frac{2q}{3}\) placed at points A, B and C, respectively, as shown in the figure. Take O to be the centre of the circle of radius \(R\) and angle CAB = 60&deg;",
    img(23, 8, (380, 965, 640, 1215), "a circle with centre O and x and y axes; points A, B and C on the circle with AB a diameter through O, and angle CAB marked 60 degrees")),
  opts(r"The electric field at point O is \(\frac{q}{8\pi\varepsilon_0 R^2}\) directed along the negative \(x\)-axis",
       r"The potential energy of the system is zero",
       r"The magnitude of the force between the charges at C and B is \(\frac{q^2}{54\pi\varepsilon_0 R^2}\)",
       r"The potential at point O is \(\frac{q}{12\pi\varepsilon_0 R}\)"),
  ["C"], None)

at(9)

q(24, "Nuclei",
  p(r"A radioactive sample S1 having an activity of \(5\ \mu\)Ci has twice the number of nuclei as another sample S2 which has an activity of \(10\ \mu\)Ci. The half lives of S1 and S2 can be"),
  opts("20 years and 5 years, respectively", "20 years and 10 years, respectively", "10 years each", "5 years each"),
  ["A"], None)

q(25, "Waves",
  p(r"A transverse sinusoidal wave moves along a string in the positive \(x\)-direction at a speed of 10 cm/s. The wavelength of the wave is 0.5 m and its amplitude is 10 cm. At a particular time \(t\), the snap-shot of the wave is shown in figure. The velocity of point P when its displacement is 5 cm is",
    img(25, 9, (270, 700, 640, 930), "snapshot of a sinusoidal wave y against x, rising from the origin to a crest and falling through the point P on its descending part")),
  opts(r"\(\frac{\sqrt{3}\pi}{50}\hat{j}\) m/s", r"\(-\frac{\sqrt{3}\pi}{50}\hat{j}\) m/s",
       r"\(\frac{\sqrt{3}\pi}{50}\hat{i}\) m/s", r"\(-\frac{\sqrt{3}\pi}{50}\hat{i}\) m/s"),
  ["A"], None)

at(10)

q(26, "Oscillations",
  p(r"A block (B) is attached to two unstretched springs S1 and S2 with spring constants \(k\) and \(4k\), respectively (see figure I). The other ends are attached to identical supports M1 and M2 not attached to the walls. The springs and supports have negligible mass. There is no friction anywhere. The block B is displaced towards wall 1 by a small distance \(x\) (figure II) and released. The block returns and moves a maximum distance \(y\) towards wall 2. Displacements \(x\) and \(y\) are measured with respect to the equilibrium position of the block B. The ratio \(\frac{y}{x}\) is",
    img(26, 10, (270, 335, 830, 570), "figure I: block B between springs S2 (left, to support M2, wall 2) and S1 (right, to support M1, wall 1); figure II: B displaced a distance x towards wall 1, support M2 has moved a distance x away from wall 2")),
  opts("4", "2", r"\(\frac{1}{2}\)", r"\(\frac{1}{4}\)"),
  ["C"], None)

q(27, "Work, Energy and Power",
  p(r"A bob of mass M is suspended by a massless string of length L. The horizontal velocity V at position A is just sufficient to make it reach the point B. The angle \(\theta\) at which the speed of the bob is half of that at A, satisfies",
    img(27, 10, (370, 880, 580, 1120), "a vertical circle of radius L with lowest point A where the bob has horizontal velocity V, topmost point B, and the string making angle theta with the upward vertical at the bob's position")),
  opts(r"\(\theta = \frac{\pi}{4}\)", r"\(\frac{\pi}{4} \lt \theta \lt \frac{\pi}{2}\)",
       r"\(\frac{\pi}{2} \lt \theta \lt \frac{3\pi}{4}\)", r"\(\frac{3\pi}{4} \lt \theta \lt \pi\)"),
  ["D"], None)

at(11)

q(28, "Mechanical Properties of Fluids",
  p(r"A glass tube of uniform internal radius (\(r\)) has a valve separating the two identical ends. Initially, the valve is in a tightly closed position. End 1 has a hemispherical soap bubble of radius \(r\). End 2 has sub-hemispherical soap bubble as shown in figure. Just after opening the valve,",
    img(28, 11, (330, 215, 740, 435), "an inverted U-shaped glass tube with a valve at the top; end 1 on the right has a hemispherical soap bubble and end 2 on the left has a flatter, sub-hemispherical soap bubble")),
  opts(r"air from end 1 flows towards end 2. No change in the volume of the soap bubbles",
       r"air from end 1 flows towards end 2. Volume of the soap bubble at end 1 decreases",
       r"no change occurs",
       r"air from end 2 flows towards end 1. Volume of the soap bubble at end 1 increases"),
  ["B"], None)

q(29, "Waves",
  p(r"A vibrating string of certain length \(\ell\) under a tension T resonates with a mode corresponding to the first overtone (third harmonic) of an air column of length 75 cm inside a tube closed at one end. The string also generates 4 beats per second when excited along with a tuning fork of frequency \(n\). Now when the tension of the string is slightly increased the number of beats reduces to 2 per second. Assuming the velocity of sound in air to be 340 m/s, the frequency \(n\) of the tuning fork in Hz is"),
  opts("344", "336", "117.3", "109.3"),
  ["A"], None)

at(12)

q(30, "Electrostatic Potential and Capacitance",
  p(r"A parallel plate capacitor C with plates of unit area and separation \(d\) is filled with a liquid of dielectric constant \(K = 2\). The level of liquid is \(\frac{d}{3}\) initially. Suppose the liquid level decreases at a constant speed V, the time constant as a function of time \(t\) is",
    img(30, 12, (350, 225, 670, 445), "a capacitor C with plate separation d, liquid filling the lower part to a height d/3, connected in series with a resistor R and a battery")),
  opts(r"\(\frac{6\varepsilon_0 R}{5d + 3Vt}\)",
       r"\(\frac{(15d + 9Vt)\varepsilon_0 R}{2d^2 - 3dVt - 9V^2t^2}\)",
       r"\(\frac{6\varepsilon_0 R}{5d - 3Vt}\)",
       r"\(\frac{(15d - 9Vt)\varepsilon_0 R}{2d^2 + 3dVt - 9V^2t^2}\)"),
  ["A"], None)

q(31, "Ray Optics and Optical Instruments",
  p(r"A light beam is traveling from Region I to Region IV (Refer Figure). The refractive index in Regions I, II, III and IV are \(n_0\), \(\frac{n_0}{2}\), \(\frac{n_0}{6}\) and \(\frac{n_0}{8}\), respectively. The angle of incidence \(\theta\) for which the beam just misses entering Region IV is",
    img(31, 12, (230, 935, 890, 1160), "four vertical regions: I (index n0) up to 0, II (n0/2) from 0 to 0.2 m, III (n0/6) from 0.2 m to 0.6 m, IV (n0/8) beyond 0.6 m; a ray in region I meets the first boundary at angle of incidence theta")),
  opts(r"\(\sin^{-1}\left(\frac{3}{4}\right)\)", r"\(\sin^{-1}\left(\frac{1}{8}\right)\)",
       r"\(\sin^{-1}\left(\frac{1}{4}\right)\)", r"\(\sin^{-1}\left(\frac{1}{3}\right)\)"),
  ["B"], None)

at(13)

q(32, "Motion in a Plane",
  p(r"STATEMENT-1", r"For an observer looking out through the window of a fast moving train, the nearby objects appear to move in the opposite direction to the train, while the distant objects appear to be stationary.",
    r"and", r"STATEMENT-2",
    r"If the observer and the object are moving at velocities \(\vec{V}_1\) and \(\vec{V}_2\) respectively with reference to a laboratory frame, the velocity of the object with respect to the observer is \(\vec{V}_2 - \vec{V}_1\)."),
  STMT, ["B"], None)

q(33, "Laws of Motion",
  p(r"STATEMENT-1", r"It is easier to pull a heavy object than to push it on a level ground.",
    r"and", r"STATEMENT-2",
    r"The magnitude of frictional force depends on the nature of the two surfaces in contact."),
  STMT, ["B"], None)

at(14)

q(34, "Electrostatic Potential and Capacitance",
  p(r"STATEMENT-1", r"For practical purposes, the earth is used as a reference at zero potential in electrical circuits.",
    r"and", r"STATEMENT-2",
    r"The electrical potential of a sphere of radius \(R\) with charge \(Q\) uniformly distributed on the surface is given by \(\frac{Q}{4\pi\varepsilon_0 R}\)."),
  STMT, ["A"], None)

q(35, "Magnetism and Matter",
  p(r"STATEMENT-1", r"The sensitivity of a moving coil galvanometer is increased by placing a suitable magnetic material as a core inside the coil.",
    r"and", r"STATEMENT-2",
    r"Soft iron has a high magnetic permeability and cannot be easily magnetized or demagnetized."),
  STMT, ["C"], None)

at(15)

PARA1 = lambda n: p(
    r"The nuclear charge (\(Ze\)) is non-uniformly distributed within a nucleus of radius \(R\). The charge density \(\rho(r)\) [charge per unit volume] is dependent only on the radial distance \(r\) from the centre of the nucleus as shown in figure. The electric field is only along the radial direction.",
    img(n, 15, (410, 255, 860, 495), "graph of charge density rho(r) against r: constant at the value d from r = 0 up to r = a, then decreasing linearly to zero at r = R"))

q(36, "Electric Charges and Fields",
  PARA1(36) + p(r"The electric field at \(r = R\) is"),
  opts(r"independent of \(a\)", r"directly proportional to \(a\)", r"directly proportional to \(a^2\)", r"inversely proportional to \(a\)"),
  ["A"], None)

q(37, "Electric Charges and Fields",
  PARA1(37) + p(r"For \(a = 0\), the value of \(d\) (maximum value of \(\rho\) as shown in the figure) is"),
  opts(r"\(\frac{3Ze}{4\pi R^3}\)", r"\(\frac{3Ze}{\pi R^3}\)", r"\(\frac{4Ze}{3\pi R^3}\)", r"\(\frac{Ze}{3\pi R^3}\)"),
  ["B"], None)

q(38, "Electric Charges and Fields",
  PARA1(38) + p(r"The electric field within the nucleus is generally observed to be linearly dependent on \(r\). This implies"),
  opts(r"\(a = 0\)", r"\(a = \frac{R}{2}\)", r"\(a = R\)", r"\(a = \frac{2R}{3}\)"),
  ["C"], None)

at(16)

PARA2 = lambda n: p(
    r"A uniform thin cylindrical disk of mass \(M\) and radius \(R\) is attached to two identical massless springs of spring constant \(k\) which are fixed to the wall as shown in the figure. The springs are attached to the axle of the disk symmetrically on either side at a distance \(d\) from its centre. The axle is massless and both the springs and the axle are in a horizontal plane. The unstretched length of each spring is \(L\). The disk is initially at its equilibrium position with its centre of mass (CM) at a distance \(L\) from the wall. The disk rolls without slipping with velocity \(\vec{V}_0 = V_0\hat{i}\). The coefficient of friction is \(\mu\).",
    img(n, 16, (330, 455, 880, 775), "a disk of radius R rolling along the x-axis with velocity V0, its axle joined by two springs, each at distance d from the centre, to a wall"))

q(39, "System of Particles and Rotational Motion",
  PARA2(39) + p(r"The net external force acting on the disk when its centre of mass is at displacement \(x\) with respect to its equilibrium position is"),
  opts(r"\(-kx\)", r"\(-2kx\)", r"\(-\frac{2kx}{3}\)", r"\(-\frac{4kx}{3}\)"),
  ["D"], None)

q(40, "Oscillations",
  PARA2(40) + p(r"The centre of mass of the disk undergoes simple harmonic motion with angular frequency \(\omega\) equal to"),
  opts(r"\(\sqrt{\frac{k}{M}}\)", r"\(\sqrt{\frac{2k}{M}}\)", r"\(\sqrt{\frac{2k}{3M}}\)", r"\(\sqrt{\frac{4k}{3M}}\)"),
  ["D"], None)

q(41, "System of Particles and Rotational Motion",
  PARA2(41) + p(r"The maximum value of \(V_0\) for which the disk will roll without slipping is"),
  opts(r"\(\mu g\sqrt{\frac{M}{k}}\)", r"\(\mu g\sqrt{\frac{M}{2k}}\)", r"\(\mu g\sqrt{\frac{3M}{k}}\)", r"\(\mu g\sqrt{\frac{5M}{2k}}\)"),
  ["C"], None)

paper.save()
