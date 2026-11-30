"""JEE Advanced 2012 Paper 1, Physics (Q1 - Q20 as printed), from the official archived paper."""
from transcribe.kit import Paper, opts, p
paper = Paper("2012-p1-phy")
q, img, at = paper.q, paper.img, paper.at

at(1)

q(1, "System of Particles and Rotational Motion",
  p(r"A thin uniform rod, pivoted at \(O\), is rotating in the horizontal plane with constant angular speed \(\omega\), as shown in the figure. At time \(t = 0\), a small insect starts from \(O\) and moves with constant speed \(v\) with respect to the rod towards the other end. It reaches the end of the rod at \(t = T\) and stops. The angular speed of the system remains \(\omega\) throughout. The magnitude of the torque (\(|\vec{\tau}|\)) on the system about \(O\), as a function of time is best represented by which plot ?",
    img(1, 1, (775, 390, 1000, 525), "a rod pivoted at O rotating with angular speed omega about the vertical z axis, with an insect moving along it with speed v")),
  opts(img(1, 1, (205, 735, 510, 950), "graph of torque magnitude against time: rises linearly from 0 until time T, then stays constant"),
       img(1, 1, (660, 735, 985, 955), "graph of torque magnitude against time: rises linearly from 0 until time T, then drops to zero"),
       img(1, 1, (205, 995, 510, 1220), "graph of torque magnitude against time: rises along a curve from 0 until time T, then stays constant"),
       img(1, 1, (660, 995, 985, 1220), "graph of torque magnitude against time: rises along a curve from 0 until time T, then drops to zero")),
  ["B"], None)

at(2)

q(2, "Thermal Properties of Matter",
  p(r"Three very large plates of same area are kept parallel and close to each other. They are considered as ideal black surfaces and have very high thermal conductivity. The first and third plates are maintained at temperatures \(2T\) and \(3T\) respectively. The temperature of the middle (i.e. second) plate under steady state condition is"),
  opts(r"\(\left(\frac{65}{2}\right)^{1/4} T\)", r"\(\left(\frac{97}{4}\right)^{1/4} T\)",
       r"\(\left(\frac{97}{2}\right)^{1/4} T\)", r"\((97)^{1/4} T\)"),
  ["C"], None)

q(3, "Electric Charges and Fields",
  p(r"Consider a thin spherical shell of radius \(R\) with its centre at the origin, carrying uniform positive surface charge density. The variation of the magnitude of the electric field \(|\vec{E}(r)|\) and the electric potential \(V(r)\) with the distance \(r\) from the centre, is best represented by which graph ?"),
  opts(img(3, 2, (240, 760, 625, 1020), "graphs of E (solid) and V (dashed) against r: E rises linearly inside the shell, V is discontinuous"),
       img(3, 2, (730, 760, 1120, 1020), "graphs of E and V against r: E constant inside the shell and V falls outside"),
       img(3, 2, (240, 1070, 625, 1330), "graphs of E and V against r: constant and linear parts inside the shell"),
       img(3, 2, (730, 1070, 1120, 1330), "graphs of E and V against r: E zero inside the shell and jumping to a maximum at R then falling, V constant inside and falling outside")),
  ["D"], None)

at(3)

q(4, "Units and Measurement",
  p(r"In the determination of Young's modulus \(\left(Y = \frac{4MLg}{\pi l d^2}\right)\) by using Searle's method, a wire of length \(L = 2\) m and diameter \(d = 0.5\) mm is used. For a load \(M = 2.5\) kg, an extension \(l = 0.25\) mm in the length of the wire is observed. Quantities \(d\) and \(l\) are measured using a screw gauge and a micrometer, respectively. They have the same pitch of 0.5 mm. The number of divisions on their circular scale is 100. The contributions to the maximum probable error of the \(Y\) measurement"),
  opts(r"due to the errors in the measurements of \(d\) and \(l\) are the same.",
       r"due to the error in the measurement of \(d\) is twice that due to the error in the measurement of \(l\).",
       r"due to the error in the measurement of \(l\) is twice that due to the error in the measurement of \(d\).",
       r"due to the error in the measurement of \(d\) is four times that due to the error in the measurement of \(l\)."),
  ["A"], None)

at(4)

q(5, "Oscillations",
  p(r"A small block is connected to one end of a massless spring of un-stretched length 4.9 m. The other end of the spring (see the figure) is fixed. The system lies on a horizontal frictionless surface. The block is stretched by 0.2 m and released from rest at \(t = 0\). It then executes simple harmonic motion with angular frequency \(\omega = \frac{\pi}{3}\) rad/s. Simultaneously at \(t = 0\), a small pebble is projected with speed \(v\) from point \(P\) at an angle of 45&deg; as shown in the figure. Point \(P\) is at a horizontal distance of 10 m from \(O\). If the pebble hits the block at \(t = 1\) s, the value of \(v\) is (take g = 10 m/s<sup>2</sup>)",
    img(5, 4, (190, 450, 720, 670), "a block attached to a spring fixed at O on the z axis, on a horizontal x axis, with point P at 10 m from O from where a pebble is projected at 45 degrees with speed v")),
  opts(r"\(\sqrt{50}\) m/s", r"\(\sqrt{51}\) m/s", r"\(\sqrt{52}\) m/s", r"\(\sqrt{53}\) m/s"),
  ["A"], None)

q(6, "Wave Optics",
  p(r"Young's double slit experiment is carried out by using green, red and blue light, one color at a time. The fringe widths recorded are \(\beta_G\), \(\beta_R\) and \(\beta_B\), respectively. Then,"),
  opts(r"\(\beta_G > \beta_B > \beta_R\)", r"\(\beta_B > \beta_G > \beta_R\)",
       r"\(\beta_R > \beta_B > \beta_G\)", r"\(\beta_R > \beta_G > \beta_B\)"),
  ["D"], None)

at(5)

q(7, "System of Particles and Rotational Motion",
  p(r"A small mass \(m\) is attached to a massless string whose other end is fixed at \(P\) as shown in the figure. The mass is undergoing circular motion in the \(x\)-\(y\) plane with centre at \(O\) and constant angular speed \(\omega\). If the angular momentum of the system, calculated about \(O\) and \(P\) are denoted by \(\vec{L}_O\) and \(\vec{L}_P\) respectively, then",
    img(7, 5, (110, 340, 300, 620), "a mass m on a string fixed at P moving in a horizontal circle centred at O below P with angular speed omega, z axis upward")),
  opts(r"\(\vec{L}_O\) and \(\vec{L}_P\) <b>do not</b> vary with time.",
       r"\(\vec{L}_O\) varies with time while \(\vec{L}_P\) remains constant.",
       r"\(\vec{L}_O\) remains constant while \(\vec{L}_P\) varies with time.",
       r"\(\vec{L}_O\) and \(\vec{L}_P\) both vary with time."),
  ["C"], None)

at(6)

q(8, "Kinetic Theory",
  p(r"A mixture of 2 moles of helium gas (atomic mass = 4 amu) and 1 mole of argon gas (atomic mass = 40 amu) is kept at 300 K in a container. The ratio of the rms speeds \(\left(\frac{v_{rms}(\text{helium})}{v_{rms}(\text{argon})}\right)\) is"),
  opts("0.32", "0.45", "2.24", "3.16"),
  ["D"], None)

q(9, "Electric Charges and Fields",
  p(r"Two large vertical and parallel metal plates having a separation of 1 cm are connected to a DC voltage source of potential difference \(X\). A proton is released at rest midway between the two plates. It is found to move at 45&deg; to the vertical JUST after release. Then \(X\) is nearly"),
  opts(r"\(1 \times 10^{-5}\) V", r"\(1 \times 10^{-7}\) V", r"\(1 \times 10^{-9}\) V", r"\(1 \times 10^{-10}\) V"),
  ["C"], None)

q(10, "Ray Optics and Optical Instruments",
  p(r"A bi-convex lens is formed with two thin plano-convex lenses as shown in the figure. Refractive index \(n\) of the first lens is 1.5 and that of the second lens is 1.2. Both the curved surfaces are of the same radius of curvature \(R = 14\) cm. For this bi-convex lens, for an object distance of 40 cm, the image distance will be",
    img(10, 6, (170, 1030, 450, 1305), "a bi-convex lens made of two plano-convex halves, the left of refractive index 1.5 and the right of 1.2, each curved surface of radius R = 14 cm")),
  opts("&minus;280.0 cm.", "40.0 cm.", "21.5 cm.", "13.3 cm."),
  ["B"], None)

at(7)

q(11, "Electric Charges and Fields",
  p(r"A cubical region of side \(a\) has its centre at the origin. It encloses three fixed point charges, \(-q\) at \((0, -a/4, 0)\), \(+3q\) at \((0, 0, 0)\) and \(-q\) at \((0, +a/4, 0)\). Choose the correct option(s).",
    img(11, 7, (140, 500, 500, 770), "a cube of side a centred at the origin with charges -q, 3q and -q along the y axis")),
  opts(r"The net electric flux crossing the plane \(x = +a/2\) is equal to the net electric flux crossing the plane \(x = -a/2\).",
       r"The net electric flux crossing the plane \(y = +a/2\) is more than the net electric flux crossing the plane \(y = -a/2\).",
       r"The net electric flux crossing the entire region is \(\frac{q}{\varepsilon_0}\).",
       r"The net electric flux crossing the plane \(z = +a/2\) is equal to the net electric flux crossing the plane \(x = +a/2\)."),
  ["A", "C", "D"], None, multi=True)

at(8)

q(12, "Current Electricity",
  p("For the resistance network shown in the figure, choose the correct option(s).",
    img(12, 8, (165, 285, 535, 615), "a resistance network with nodes P, Q, S, T, resistors of 2, 1, 4 and 2 ohm, a 12 V battery and currents I1 and I2")),
  opts("The current through \\(PQ\\) is zero.", r"\(I_1 = 3\) A.",
       r"The potential at \(S\) is less than that at \(Q\).", r"\(I_2 = 2\) A."),
  ["A", "B", "C", "D"], None, multi=True)

q(13, "Laws of Motion",
  p(r"A small block of mass of 0.1 kg lies on a fixed inclined plane \(PQ\) which makes an angle \(\theta\) with the horizontal. A horizontal force of 1 N acts on the block through its center of mass as shown in the figure. The block remains stationary if (take g = 10 m/s<sup>2</sup>)",
    img(13, 8, (180, 920, 600, 1200), "a block on an inclined plane PQ inclined at angle theta to the horizontal OP, with a horizontal force of 1 N acting on the block")),
  opts(r"\(\theta = 45^\circ\)", r"\(\theta > 45^\circ\) and a frictional force acts on the block towards \(P\).",
       r"\(\theta > 45^\circ\) and a frictional force acts on the block towards \(Q\).",
       r"\(\theta < 45^\circ\) and a frictional force acts on the block towards \(Q\)."),
  ["A", "C"], None, multi=True)

at(9)

q(14, "Moving Charges and Magnetism",
  p(r"Consider the motion of a positive point charge in a region where there are simultaneous uniform electric and magnetic fields \(\vec{E} = E_0\hat{j}\) and \(\vec{B} = B_0\hat{j}\). At time \(t = 0\), this charge has velocity \(\vec{v}\) in the \(x\)-\(y\) plane, making an angle \(\theta\) with the \(x\)-axis. Which of the following option(s) is(are) correct for time \(t > 0\) ?"),
  opts(r"If \(\theta = 0^\circ\), the charge moves in a circular path in the \(x\)-\(z\) plane.",
       r"If \(\theta = 0^\circ\), the charge undergoes helical motion with constant pitch along the \(y\)-axis.",
       r"If \(\theta = 10^\circ\), the charge undergoes helical motion with its pitch increasing with time, along the \(y\)-axis.",
       r"If \(\theta = 90^\circ\), the charge undergoes linear but accelerated motion along the \(y\)-axis."),
  ["C", "D"], None, multi=True)

q(15, "Waves",
  p("A person blows into open-end of a long pipe. As a result, a high-pressure pulse of air travels down the pipe. When this pulse reaches the other end of the pipe,"),
  opts("a high-pressure pulse starts traveling up the pipe, if the other end of the pipe is open.",
       "a low-pressure pulse starts traveling up the pipe, if the other end of the pipe is open.",
       "a low-pressure pulse starts traveling up the pipe, if the other end of the pipe is closed.",
       "a high-pressure pulse starts traveling up the pipe, if the other end of the pipe is closed."),
  ["B", "D"], None, multi=True)

at(10)

q(16, "Electric Charges and Fields",
  p(r"An infinitely long solid cylinder of radius \(R\) has a uniform volume charge density \(\rho\). It has a spherical cavity of radius \(R/2\) with its centre on the axis of the cylinder, as shown in the figure. The magnitude of the electric field at the point \(P\), which is at a distance \(2R\) from the axis of the cylinder, is given by the expression \(\frac{23\rho R}{16k\varepsilon_0}\). The value of \(k\) is",
    img(16, 10, (160, 520, 560, 915), "a long cylinder of radius R along the z axis with a spherical cavity of radius R/2 centred on the axis, and a point P on the y axis at distance 2R from the axis")),
  [], {"value": 6, "tolerance": 0}, None)

q(17, "Moving Charges and Magnetism",
  p(r"A cylindrical cavity of diameter \(a\) exists inside a cylinder of diameter \(2a\) as shown in the figure. Both the cylinder and the cavity are infinitely long. A uniform current density \(J\) flows along the length. If the magnitude of the magnetic field at the point \(P\) is given by \(\frac{N}{12}\mu_0 a J\), then the value of \(N\) is",
    img(17, 10, (170, 1260, 470, 1500), "a circular cross-section of diameter 2a with a circular cavity of diameter a touching the centre O, and the point P on the left edge on the line through the centres")),
  [], {"value": 5, "tolerance": 0}, None)

at(11)

q(18, "System of Particles and Rotational Motion",
  p(r"A lamina is made by removing a small disc of diameter \(2R\) from a bigger disc of uniform mass density and radius \(2R\), as shown in the figure. The moment of inertia of this lamina about axes passing through \(O\) and \(P\) is \(I_O\) and \(I_P\), respectively. Both these axes are perpendicular to the plane of the lamina. The ratio \(\frac{I_P}{I_O}\) to the nearest integer is",
    img(18, 11, (120, 280, 420, 520), "a large disc of radius 2R with a small disc of diameter 2R removed, O the centre of the large disc and P a point at distance 2R from O")),
  [], {"value": 3, "tolerance": 0}, None)

q(19, "Electromagnetic Induction",
  p(r"A circular wire loop of radius \(R\) is placed in the \(x\)-\(y\) plane centered at the origin \(O\). A square loop of side \(a\) (\(a \ll R\)) having two turns is placed with its center at \(z = \sqrt{3}R\) along the axis of the circular wire loop, as shown in figure. The plane of the square loop makes an angle of 45&deg; with respect to the \(z\)-axis. If the mutual inductance between the loops is given by \(\frac{\mu_0 a^2}{2^{p/2} R}\), then the value of \(p\) is",
    img(19, 11, (120, 900, 500, 1300), "a circular loop of radius R in the x-y plane centred at O and a small square loop of side a at height root 3 R on the z axis, its plane tilted at 45 degrees to the z axis")),
  [], {"value": 7, "tolerance": 0}, None)

q(20, "Dual Nature of Radiation and Matter",
  p(r"A proton is fired from very far away towards a nucleus with charge \(Q = 120\,e\), where \(e\) is the electronic charge. It makes a closest approach of 10 fm to the nucleus. The de Broglie wavelength (in units of fm) of the proton at its start is: (take the proton mass, \(m_p = (5/3) \times 10^{-27}\) kg; \(h/e = 4.2 \times 10^{-15}\) J.s/C; \(\frac{1}{4\pi\varepsilon_0} = 9 \times 10^9\) m/F; 1 fm = \(10^{-15}\) m)"),
  [], {"value": 7, "tolerance": 0}, None)

paper.save()
