"""JEE Advanced 2012 Paper 2, Physics (Q1 - Q20 as printed), from the official archived paper."""
from transcribe.kit import Paper, opts, p
paper = Paper("2012-p2-phy")
q, img, at = paper.q, paper.img, paper.at

at(1)

q(1, "Moving Charges and Magnetism",
  p(r"A loop carrying current \(I\) lies in the \(x\)-\(y\) plane as shown in the figure. The unit vector \(\hat{k}\) is coming out of the plane of the paper. The magnetic moment of the current loop is",
    img(1, 1, (110, 440, 460, 750), "a current loop in the x-y plane made of four semicircular arcs on the sides of a square of side a, with current I flowing anticlockwise")),
  opts(r"\(a^2 I \hat{k}\)", r"\(\left(\frac{\pi}{2} + 1\right) a^2 I \hat{k}\)",
       r"\(-\left(\frac{\pi}{2} + 1\right) a^2 I \hat{k}\)", r"\((2\pi + 1) a^2 I \hat{k}\)"),
  ["B"], None)

q(2, "Moving Charges and Magnetism",
  p(r"An infinitely long hollow conducting cylinder with inner radius \(R/2\) and outer radius \(R\) carries a uniform current density along its length. The magnitude of the magnetic field, \(|\vec{B}|\) as a function of the radial distance \(r\) from the axis is best represented by"),
  opts(img(2, 1, (180, 1060, 570, 1280), "graph of B against r: rises linearly from 0 to R/2, constant from R/2 to R, then falls"),
       img(2, 1, (670, 1060, 1060, 1280), "graph of B against r: zero up to R/2, jumps to a constant value until R, then falls"),
       img(2, 1, (180, 1320, 570, 1540), "graph of B against r: zero up to R/2, jumps to a nonzero value and rises gradually until R, then falls"),
       img(2, 1, (670, 1320, 1060, 1540), "graph of B against r: zero up to R/2, rises continuously to a peak at R, then falls")),
  ["D"], None)

at(2)

q(3, "Mechanical Properties of Fluids",
  p(r"A thin uniform cylindrical shell, closed at both ends, is partially filled with water. It is floating vertically in water in half-submerged state. If \(\rho_c\) is the relative density of the material of the shell with respect to water, then the correct statement is that the shell is"),
  opts(r"more than half-filled if \(\rho_c\) is less than 0.5.", r"more than half-filled if \(\rho_c\) is more than 1.0.",
       r"half-filled if \(\rho_c\) is more than 0.5.", r"less than half-filled if \(\rho_c\) is less than 0.5."),
  ["A"], None)

q(4, "Electrostatic Potential and Capacitance",
  p(r"In the given circuit, a charge of +80 \(\mu\)C is given to the upper plate of the 4 \(\mu\)F capacitor. Then in the steady state, the charge on the upper plate of the 3 \(\mu\)F capacitor is",
    img(4, 2, (140, 680, 420, 1010), "a 4 microfarad capacitor with +80 microcoulomb on its upper plate, in series with 2 microfarad and 3 microfarad capacitors in parallel, whose lower ends are earthed")),
  opts(r"+32 \(\mu\)C", r"+40 \(\mu\)C", r"+48 \(\mu\)C", r"+80 \(\mu\)C"),
  ["C"], None)

q(5, "Thermodynamics",
  p(r"Two moles of ideal helium gas are in a rubber balloon at 30&deg;C. The balloon is fully expandable and can be assumed to require no energy in its expansion. The temperature of the gas in the balloon is slowly changed to 35&deg;C. The amount of heat required in raising the temperature is nearly (take \(R = 8.31\) J/mol.K)"),
  opts("62 J", "104 J", "124 J", "208 J"),
  ["D"], None)

at(3)

q(6, "Laws of Motion",
  p(r"Consider a disc rotating in the horizontal plane with a constant angular speed \(\omega\) about its centre \(O\). The disc has a shaded region on one side of the diameter and an unshaded region on the other side as shown in the figure. When the disc is in the orientation as shown, two pebbles \(P\) and \(Q\) are simultaneously projected at an angle towards \(R\). The velocity of projection is in the \(y\)-\(z\) plane and is same for both pebbles with respect to the disc. Assume that (i) they land back on the disc before the disc has completed \(\frac{1}{8}\) rotation, (ii) their range is less than half the disc radius, and (iii) \(\omega\) remains constant throughout. Then",
    img(6, 3, (110, 480, 450, 710), "a disc rotating about its centre O with angular speed omega, shaded on the left of the vertical diameter, with points R at the top, Q just above O and P at the bottom on the diameter")),
  opts(r"\(P\) lands in the shaded region and \(Q\) in the unshaded region.", r"\(P\) lands in the unshaded region and \(Q\) in the shaded region.",
       r"Both \(P\) and \(Q\) land in the unshaded region.", r"Both \(P\) and \(Q\) land in the shaded region."),
  ["C", "D"], None,
  note="The official answer printed is 'C or D'; both options are accepted.")

q(7, "Experimental Skills",
  p(r"A student is performing the experiment of Resonance Column. The diameter of the column tube is 4 cm. The frequency of the tuning fork is 512 Hz. The air temperature is 38&deg;C in which the speed of sound is 336 m/s. The zero of the meter scale coincides with the top end of the Resonance Column tube. When the first resonance occurs, the reading of the water level in the column is"),
  opts("14.0 cm", "15.2 cm", "16.4 cm", "17.6 cm"),
  ["B"], None)

at(4)

q(8, "Motion in a Plane",
  p(r"Two identical discs of same radius \(R\) are rotating about their axes in opposite directions with the same constant angular speed \(\omega\). The discs are in the same horizontal plane. At time \(t = 0\), the points \(P\) and \(Q\) are facing each other as shown in the figure. The relative speed between the two points \(P\) and \(Q\) is \(v_r\). In one time period (\(T\)) of rotation of the discs, \(v_r\) as a function of time is best represented by",
    img(8, 4, (560, 200, 1140, 460), "two identical discs side by side rotating in opposite senses with angular speed omega, with the facing points P and Q on the horizontal diameters")),
  opts(img(8, 4, (150, 630, 640, 830), "graph of v_r against t: two arches, each starting and ending at zero, over one period T"),
       img(8, 4, (640, 630, 1130, 830), "graph of v_r against t: starts at a nonzero value, dips to zero, rises to an arch, dips to zero and ends at a nonzero value"),
       img(8, 4, (150, 890, 640, 1100), "graph of v_r against t: four arches, each starting and ending at zero, over one period T"),
       img(8, 4, (640, 890, 1130, 1100), "graph of v_r against t: four dips to zero with arches between, starting and ending at a nonzero value")),
  ["A"], None)

at(5)

PARA_9 = (r"Most materials have the refractive index, \(n > 1\). So, when a light ray from air enters a naturally occurring material, then by Snell's law, \(\frac{\sin\theta_1}{\sin\theta_2} = \frac{n_2}{n_1}\), it is understood that the refracted ray bends towards the normal. But it never emerges on the same side of the normal as the incident ray. According to electromagnetism, the refractive index of the medium is given by the relation, \(n = \left(\frac{c}{v}\right) = \pm\sqrt{\varepsilon_r \mu_r}\), where c is the speed of electromagnetic waves in vacuum, \(v\) its speed in the medium, \(\varepsilon_r\) and \(\mu_r\) are the relative permittivity and permeability of the medium respectively.",
          r"In normal materials, both \(\varepsilon_r\) and \(\mu_r\) are positive, implying positive \(n\) for the medium. When both \(\varepsilon_r\) and \(\mu_r\) are negative, one must choose the negative root of \(n\). Such negative refractive index materials can now be artificially prepared and are called meta-materials. They exhibit significantly different optical behavior, without violating any physical laws. Since \(n\) is negative, it results in a change in the direction of propagation of the refracted light. However, similar to normal materials, the frequency of light remains unchanged upon refraction even in meta-materials.")

q(9, "Ray Optics and Optical Instruments",
  p(*PARA_9, "For light incident from air on a meta-material, the appropriate ray diagram is"),
  opts(img(9, 5, (150, 880, 450, 1170), "ray from air at angle theta 1 refracted into the meta-material on the opposite side of the normal, bent towards the normal"),
       img(9, 5, (620, 880, 920, 1170), "ray from air at angle theta 1 travelling along the surface of the meta-material"),
       img(9, 5, (150, 1190, 450, 1470), "ray from air at angle theta 1 refracted into the meta-material on the same side of the normal as the incident ray, at angle theta 2 to the normal"),
       img(9, 5, (620, 1190, 920, 1470), "ray from air at angle theta 1 refracted into the meta-material on the opposite side of the normal, bent away from the normal")),
  ["C"], None)

at(6)

q(10, "Ray Optics and Optical Instruments",
  p(*PARA_9, "Choose the correct statement."),
  opts(r"The speed of light in the meta-material is \(v = c|n|\)", r"The speed of light in the meta-material is \(v = \frac{c}{|n|}\)",
       r"The speed of light in the meta-material is \(v = c\).",
       r"The wavelength of the light in the meta-material (\(\lambda_m\)) is given by \(\lambda_m = \lambda_{air}|n|\), where \(\lambda_{air}\) is the wavelength of the light in air."),
  ["B"], None)

at(7)

PARA_11 = (r"The \(\beta\)-decay process, discovered around 1900, is basically the decay of a neutron (\(n\)). In the laboratory, a proton (\(p\)) and an electron (\(e^-\)) are observed as the decay products of the neutron. Therefore, considering the decay of a neutron as a two-body decay process, it was predicted theoretically that the kinetic energy of the electron should be a constant. But experimentally, it was observed that the electron kinetic energy has a continuous spectrum. Considering a three-body decay process, i.e. \(n \rightarrow p + e^- + \bar{\nu}_e\), around 1930, Pauli explained the observed electron energy spectrum. Assuming the anti-neutrino (\(\bar{\nu}_e\)) to be massless and possessing negligible energy, and the neutron to be at rest, momentum and energy conservation principles are applied. From this calculation, the maximum kinetic energy of the electron is \(0.8 \times 10^6\) eV. The kinetic energy carried by the proton is only the recoil energy.")

q(11, "Nuclei",
  p(PARA_11, "What is the maximum energy of the anti-neutrino?"),
  opts("Zero.", r"Much less than \(0.8 \times 10^6\) eV.", r"Nearly \(0.8 \times 10^6\) eV.", r"Much larger than \(0.8 \times 10^6\) eV."),
  ["C"], None)

q(12, "Nuclei",
  p(PARA_11, r"If the anti-neutrino had a mass of 3 eV/\(c^2\) (where c is the speed of light) instead of zero mass, what should be the range of the kinetic energy, \(K\), of the electron?"),
  opts(r"\(0 \le K \le 0.8 \times 10^6\) eV", r"\(3.0\ \text{eV} \le K \le 0.8 \times 10^6\) eV",
       r"\(3.0\ \text{eV} \le K \lt 0.8 \times 10^6\) eV", r"\(0 \le K \lt 0.8 \times 10^6\) eV"),
  ["D"], None)

at(8)

def para13(n):
    return (r"The general motion of a rigid body can be considered to be a combination of (i) a motion of its centre of mass about an axis, and (ii) its motion about an instantaneous axis passing through the centre of mass. These axes need not be stationary. Consider, for example, a thin uniform disc welded (rigidly fixed) horizontally at its rim to a massless stick, as shown in the figure. When the disc-stick system is rotated about the origin on a horizontal frictionless plane with angular speed \(\omega\), the motion at any instant can be taken as a combination of (i) a rotation of the centre of mass of the disc about the \(z\)-axis, and (ii) a rotation of the disc through an instantaneous vertical axis passing through its centre of mass (as is seen from the changed orientation of points \(P\) and \(Q\)). Both these motions have the same angular speed \(\omega\) in this case.",
            img(n, 8, (100, 560, 700, 770), "a disc welded at its rim to a stick rotating about the z axis with angular speed omega, shown in two positions with points P and Q on the disc"),
            r"Now consider two similar systems as shown in the figure: Case (a) the disc with its face vertical and parallel to \(x\)-\(z\) plane; Case (b) the disc with its face making an angle of 45&deg; with \(x\)-\(y\) plane and its horizontal diameter parallel to \(x\)-axis. In both the cases, the disc is welded at point \(P\), and the systems are rotated with constant angular speed \(\omega\) about the \(z\)-axis.",
            img(n, 8, (100, 920, 740, 1140), "case (a): disc with vertical face parallel to the x-z plane welded at P to a stick along the y axis; case (b): disc with its face at 45 degrees to the x-y plane welded at P"))

q(13, "System of Particles and Rotational Motion",
  p(*para13(13), r"Which of the following statements about the instantaneous axis (passing through the centre of mass) is correct?"),
  opts(r"It is vertical for both the cases (a) and (b).",
       r"It is vertical for case (a); and is at 45&deg; to the \(x\)-\(z\) plane and lies in the plane of the disc for case (b).",
       r"It is horizontal for case (a); and is at 45&deg; to the \(x\)-\(z\) plane and is normal to the plane of the disc for case (b).",
       r"It is vertical for case (a); and is at 45&deg; to the \(x\)-\(z\) plane and is normal to the plane of the disc for case (b)."),
  ["A"], None)

at(9)

q(14, "System of Particles and Rotational Motion",
  p(*para13(14), r"Which of the following statements regarding the angular speed about the instantaneous axis (passing through the centre of mass) is correct?"),
  opts(r"It is \(\sqrt{2}\omega\) for both the cases.", r"It is \(\omega\) for case (a); and \(\frac{\omega}{\sqrt{2}}\) for case (b).",
       r"It is \(\omega\) for case (a); and \(\sqrt{2}\omega\) for case (b).", r"It is \(\omega\) for both the cases."),
  ["D"], None)

at(10)

q(15, "Alternating Current",
  p(r"In the given circuit, the AC source has \(\omega = 100\) rad/s. Considering the inductor and capacitor to be ideal, the correct choice(s) is(are)",
    img(15, 10, (150, 440, 480, 680), "an AC source of 20 V in parallel with two branches: a 100 microfarad capacitor in series with a 100 ohm resistor, and a 0.5 H inductor in series with a 50 ohm resistor")),
  opts(r"The current through the circuit, \(I\) is 0.3 A.", r"The current through the circuit, \(I\) is \(0.3\sqrt{2}\) A.",
       r"The voltage across 100 \(\Omega\) resistor = \(10\sqrt{2}\) V.", r"The voltage across 50 \(\Omega\) resistor = 10 V."),
  ["A", "C"], None, multi=True, status="NEEDS_REVIEW",
  note="The official answer printed is 'C or AC'; the fuller set A and C is stored. Check which is accepted.")

q(16, "Electromagnetic Induction",
  p(r"A current carrying infinitely long wire is kept along the diameter of a circular wire loop, without touching it. The correct statement(s) is(are)"),
  opts(r"The emf induced in the loop is zero if the current is constant.", r"The emf induced in the loop is finite if the current is constant.",
       r"The emf induced in the loop is zero if the current decreases at a steady rate.", r"The emf induced in the loop is finite if the current decreases at a steady rate."),
  ["A", "C"], None, multi=True)

at(11)

q(17, "Electric Charges and Fields",
  p(r"Six point charges are kept at the vertices of a regular hexagon of side \(L\) and centre \(O\), as shown in the figure. Given that \(K = \frac{1}{4\pi\varepsilon_0}\frac{q}{L^2}\), which of the following statement(s) is(are) correct ?",
    img(17, 11, (120, 310, 560, 660), "a regular hexagon ABCDEF with charges +2q at A, +q at B, -q at C, -2q at D, -q at E and +q at F, centre O, with lines PR vertical and ST horizontal through O")),
  opts(r"The electric field at \(O\) is \(6K\) along \(OD\).", r"The potential at \(O\) is zero.",
       r"The potential at all points on the line \(PR\) is same.", r"The potential at all points on the line \(ST\) is same."),
  ["A", "B", "C"], None, multi=True)

q(18, "System of Particles and Rotational Motion",
  p(r"Two solid cylinders \(P\) and \(Q\) of same mass and same radius start rolling down a fixed inclined plane from the same height at the same time. Cylinder \(P\) has most of its mass concentrated near its surface, while \(Q\) has most of its mass concentrated near the axis. Which statement(s) is(are) correct ?"),
  opts(r"Both cylinders \(P\) and \(Q\) reach the ground at the same time.", r"Cylinder \(P\) has larger linear acceleration than cylinder \(Q\).",
       r"Both cylinders reach the ground with same translational kinetic energy.", r"Cylinder \(Q\) reaches the ground with larger angular speed."),
  ["D"], None, multi=True)

q(19, "Gravitation",
  p(r"Two spherical planets \(P\) and \(Q\) have the same uniform density \(\rho\), masses \(M_P\) and \(M_Q\), and surface areas \(A\) and \(4A\), respectively. A spherical planet \(R\) also has uniform density \(\rho\) and its mass is \((M_P + M_Q)\). The escape velocities from the planets \(P\), \(Q\) and \(R\), are \(V_P\), \(V_Q\) and \(V_R\), respectively. Then"),
  opts(r"\(V_Q > V_R > V_P\)", r"\(V_R > V_Q > V_P\)", r"\(V_R/V_P = 3\)", r"\(V_P/V_Q = \frac{1}{2}\)"),
  ["B", "D"], None, multi=True)

at(12)

q(20, "System of Particles and Rotational Motion",
  p(r"The figure shows a system consisting of (i) a ring of outer radius \(3R\) rolling clockwise without slipping on a horizontal surface with angular speed \(\omega\) and (ii) an inner disc of radius \(2R\) rotating anti-clockwise with angular speed \(\omega/2\). The ring and disc are separated by frictionless ball bearings. The system is in the \(x\)-\(z\) plane. The point \(P\) on the inner disc is at a distance \(R\) from the origin, where \(OP\) makes an angle of 30&deg; with the horizontal. Then with respect to the horizontal surface,",
    img(20, 12, (330, 410, 880, 790), "a ring of outer radius 3R rolling clockwise with angular speed omega on a horizontal surface, with an inner disc of radius 2R rotating anticlockwise with omega/2 on ball bearings, and point P at distance R from the centre O at 30 degrees to the horizontal")),
  opts(r"the point \(O\) has a linear velocity \(3R\omega\hat{i}\).", r"the point \(P\) has a linear velocity \(\frac{11}{4}R\omega\hat{i} + \frac{\sqrt{3}}{4}R\omega\hat{k}\).",
       r"the point \(P\) has a linear velocity \(\frac{13}{4}R\omega\hat{i} - \frac{\sqrt{3}}{4}R\omega\hat{k}\).",
       r"the point \(P\) has a linear velocity \(\left(3 - \frac{\sqrt{3}}{4}\right)R\omega\hat{i} + \frac{1}{4}R\omega\hat{k}\)."),
  ["A", "B"], None, multi=True)

paper.save()
