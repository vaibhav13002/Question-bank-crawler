"""JEE Advanced 2018 Paper 1, Physics (Q1 - Q18 as printed), from Resonance's questions-and-solutions PDF; answers are Resonance's (not the official final key)."""
from transcribe.kit import Paper, opts, p

paper = Paper("2018-p1-phy")
q, img, at = paper.q, paper.img, paper.at

at(3)

q(1, "Laws of Motion",
  p(r"The potential energy of a particle of mass m at a distance r from a fixed point O is given by \(V(r) = kr^2/2\), where k is a positive constant of appropriate dimensions. This particle is moving in a circular orbit of radius R about the point O. If v is the speed of the particle and L is the magnitude of its angular momentum about O, which of the following statements is (are) true?"),
  opts(r"\(v = \sqrt{\frac{k}{2m}}R\)", r"\(v = \sqrt{\frac{k}{m}}R\)", r"\(L = \sqrt{mk}R^2\)", r"\(L = \sqrt{\frac{mk}{2}}R^2\)"),
  ["B", "C"],
  p(r"\(U = \frac{kr^2}{2} \Rightarrow \vec{F} = -k\vec{r}\)",
    r"\(\frac{mv^2}{R} = kR \Rightarrow v = \sqrt{\frac{k}{m}}R\)",
    r"Angular momentum \(L = mvR = \sqrt{mk}\,R^2\)"),
  multi=True)

q(2, "System of Particles and Rotational Motion",
  p(r"Consider a body of mass 1.0 kg at rest at the origin at time t = 0. A force \(\vec{F} = (\alpha t\hat{i} + \beta\hat{j})\) is applied on the body, where \(\alpha = 1.0\ \mathrm{Ns^{-1}}\) and \(\beta = 1.0\) N. The torque acting on the body about the origin at time t = 1.0 s is \(\vec{\tau}\). Which of the following statements is (are) true?"),
  opts(r"\(|\vec{\tau}| = \frac{1}{3}\) Nm", r"The torque \(\vec{\tau}\) is in the direction of the unit vector \(+\hat{k}\)",
       r"The velocity of the body at t = 1 s is \(\vec{v} = \frac{1}{2}(\hat{i} + 2\hat{j})\) ms<sup>&minus;1</sup>",
       r"The magnitude of displacement of the body at t = 1 s is \(\frac{1}{6}\) m"),
  ["A", "C"],
  p(r"m = 1 kg",
    r"\(m\vec{a} = \vec{F} = t\hat{i} + \hat{j}\)",
    r"\(\vec{a} = t\hat{i} + \hat{j}\)",
    r"\(\frac{d\vec{v}}{dt} = t\hat{i} + \hat{j}\)",
    r"\(\vec{v} = \frac{t^2}{2}\hat{i} + t\hat{j} = \frac{1}{2}\hat{i} + \hat{j}\)",
    r"\(\vec{s} = \frac{t^3}{6}\hat{i} + \frac{t^2}{2}\hat{j}\)",
    r"\(\vec{s}(t=1) = \frac{1}{6}\hat{i} + \frac{1}{2}\hat{j}\)",
    r"\(\vec{\tau} = \vec{r} \times \vec{F} = \left[\frac{1}{6}\hat{i} + \frac{1}{2}\hat{j}\right] \times \left[\hat{i} + \hat{j}\right]\)",
    r"\(= \frac{1}{6}(\hat{i} \times \hat{j}) + \frac{1}{2}(\hat{j} \times \hat{i})\)",
    r"\(= \frac{1}{6}\hat{k} - \frac{1}{2}\hat{k} = \frac{-2}{6}\hat{k} = -\frac{1}{3}\hat{k}\)",
    r"\(|\vec{\tau}| = \frac{1}{3}\) at t = 1 sec"),
  multi=True)

at(4)

q(3, "Mechanical Properties of Fluids",
  p(r"A uniform capillary tube of inner radius r is dipped vertically into a beaker filled with water. The water rises to a height h in the capillary tube above the water surface in the beaker. The surface tension of water is \(\sigma\). The angle of contact between water and the wall of the capillary tube is \(\theta\). Ignore the mass of water in the meniscus. Which of the following statements is (are) true?"),
  opts(r"For a given material of the capillary tube, h decreases with increase in r",
       r"For a given material of the capillary tube, h is independent of \(\sigma\)",
       r"If this experiment is performed in a lift going up with a constant acceleration, then h decreases",
       r"h is proportional to contact angle \(\theta\)"),
  ["A", "C"],
  p(r"\(h = \frac{2\sigma\cos\theta}{\rho g r}\)",
    r"When lift is going up with constant acceleration \(h = \frac{2\sigma\cos\theta}{\rho(g + a)r}\)"),
  multi=True)

at(5)

q(4, "Electromagnetic Induction",
  p(r"In the figure below, the switches \(S_1\) and \(S_2\) are closed simultaneously at t = 0 and a current starts to flow in the circuit. Both the batteries have the same magnitude of the electromotive force (emf) and the polarities are as indicated in the figure. Ignore mutual inductance between the inductors. The current I in the middle wire reaches its maximum magnitude \(I_{max}\) at time t = \(\tau\). Which of the following statements is (are) true?",
    img(4, 5, (270, 285, 925, 585), "a circuit with two loops: left loop with battery V, resistor R, inductor L and switch S1; right loop with battery V, resistor R, inductor 2L and switch S2; the two loops share the middle wire carrying the current I downward")),
  opts(r"\(I_{max} = \frac{V}{2R}\)", r"\(I_{max} = \frac{V}{4R}\)", r"\(\tau = \frac{L}{R}\ell n2\)", r"\(\tau = \frac{2L}{R}\ell n2\)"),
  ["B", "D"],
  p(img(4, 5, (170, 715, 490, 860), "the equivalent circuit with loop currents i1 in the left loop and i2 in the right loop, the middle wire carrying the difference"),
    r"\(\Delta i\) (current in middle wire) \(= i_1 - i_2\)",
    r"\(= \frac{V}{R}\left(1 - e^{-\frac{Rt}{L}}\right) - \frac{V}{R}\left(1 - e^{-\frac{Rt}{2L}}\right)\)",
    r"\(= \frac{V}{R}\left(e^{-\frac{Rt}{2L}} - e^{-\frac{Rt}{L}}\right)\)",
    r"For \(i_{max}\): \(\frac{d}{dt}(\Delta i) = 0\)",
    r"\(\Rightarrow \frac{V}{R}\left(-\frac{R}{2L}e^{-\frac{Rt}{2L}} + \frac{R}{L}e^{-\frac{Rt}{L}}\right) = 0 \Rightarrow e^{-\frac{Rt}{L}} = \frac{1}{2}e^{-\frac{Rt}{2L}}\)",
    r"\(\Rightarrow e^{-\frac{Rt}{2L}} = \frac{1}{2}\) &amp; \(t = \frac{2L}{R}\ell n2\)",
    r"\(\Rightarrow i_{max} = \frac{V}{4R}\)"),
  multi=True)

at(6)

q(5, "Moving Charges and Magnetism",
  p(r"Two infinitely long straight wires lie in the xy-plane along the lines x = \(\pm\)R. The wire located at x = +R carries a constant current \(I_1\) and the wire located at x = &minus;R carries a constant current \(I_2\). A circular loop of radius R is suspended with its centre at \((0, 0, \sqrt{3}R)\) and in a plane parallel to the xy-plane. This loop carries a constant current I in the clockwise direction as seen from above the loop. The current in the wire is taken to be positive if it is in the \(+\hat{j}\) direction. Which of the following statements regarding the magnetic field \(\vec{B}\) is (are) true?"),
  opts(r"If \(I_1 = I_2\), then \(\vec{B}\) <b>cannot</b> be equal to zero at the origin (0, 0, 0)",
       r"If \(I_1 \gt 0\) and \(I_2 \lt 0\), then \(\vec{B}\) can be equal to zero at the origin (0, 0, 0)",
       r"If \(I_1 \lt 0\) and \(I_2 \gt 0\), then \(\vec{B}\) can be equal to zero at the origin (0, 0, 0)",
       r"If \(I_1 = I_2\), then the z-component of the magnetic field at the centre of the loop is \(\left(-\frac{\mu_0 I}{2R}\right)\)"),
  ["A", "B", "D"],
  p(r"Magnetic field due to ring at origin",
    r"\(= \frac{\mu_0 \times I \times R^2}{2 \times 8R^3}(-\hat{K}) = \frac{\mu_0 I}{16R}(-\hat{K})\)",
    r"Magnetic field at origin due to wires",
    r"\(= \left(\frac{\mu_0 I_1}{2\pi R} - \frac{\mu_0 I_2}{2\pi R}\right)\hat{K}\)",
    r"Here \(I_1\) and \(I_2\) will be substituted with sign",
    r"If \(I_1 = I_2\) then \(\vec{B}_0 = \frac{\mu_0 I}{16R}(-\hat{K})\)",
    r"(B) It can be zero",
    r"If \(I_1 \lt 0,\ I_2 \gt 0\) then \(\vec{B}_0 = -\left[\frac{\mu_0(I_1 + I_2)}{2\pi R} + \frac{\mu_0 I}{16R}\right]\hat{K}\)",
    r"(C) It can not be zero",
    r"(D)",
    img(5, 6, (170, 920, 450, 1135), "a circular loop with the field B1 and B2 of the two wires at its centre pointing in the plane, and the field B_ring of the loop pointing straight down"),
    r"\(B_1 = B_2\)",
    r"magnetic field along z-axis is only due to ring",
    r"\(B = \frac{\mu_0 I}{2R}\) in &minus;z direction"),
  multi=True,
  note="Resonance prints the answer only in its answer key and as the heading of the solution (A, B, D); no separate \"Ans.\" line.")

at(7)

q(6, "Thermodynamics",
  p(r"One mole of a monatomic ideal gas undergoes a cyclic process as shown in the figure (where V is the volume and T is the temperature). Which of the statements below is (are) true?",
    img(6, 7, (460, 195, 745, 430), "a T versus V graph of a cycle: process I rises steeply at nearly constant V, process II is horizontal at the higher temperature to the right, process III curves down to the lower temperature, process IV is horizontal at the lower temperature back to the left")),
  opts("Process I is an isochoric process", "In process II, gas absorbs heat", "In process IV, gas releases heat", r"Processes I and III are <b>not</b> isobaric"),
  ["B", "C", "D"],
  p(r"Process II is isothermal expansion",
    r"\(\Rightarrow\) heat is positive",
    r"Process IV is isothermal compression",
    r"\(\Rightarrow\) heat is negative"),
  multi=True)

q(7, "Motion in a Plane",
  p(r"Two vectors \(\vec{A}\) and \(\vec{B}\) are defined as \(\vec{A} = \alpha\hat{i}\) and \(\vec{B} = \alpha(\cos\omega t\,\hat{i} + \sin\omega t\,\hat{j})\), where \(\alpha\) is a constant and \(\omega = \pi/6\) rad s<sup>&minus;1</sup>. If \(|\vec{A} + \vec{B}| = \sqrt{3}\,|\vec{A} - \vec{B}|\) at time t = \(\tau\) for the first time, the value of \(\tau\), in second, is __________."),
  [], {"value": 2, "tolerance": 0},
  p(r"\(\vec{A} = a\hat{i}\) and \(\vec{B} = a\cos\omega t\,\hat{i} + a\sin\omega t\,\hat{j}\)",
    r"\(|\vec{A} + \vec{B}| = \sqrt{3}\,|\vec{A} - \vec{B}|\)",
    r"\(\sqrt{(a + a\cos\omega t)^2 + (a\sin\omega t)^2} = \sqrt{3}\sqrt{(a - a\cos\omega t)^2 + (a\sin\omega t)^2}\)",
    r"\(\Rightarrow 2\cos\frac{\omega t}{2} = \pm\sqrt{3} \times 2\sin\frac{\omega t}{2}\)",
    r"\(\tan\frac{\omega t}{2} = \pm\frac{1}{\sqrt{3}}\)",
    r"\(\frac{\omega t}{2} = n\pi \pm \frac{\pi}{6}\)",
    r"\(\frac{\pi}{12}t = n\pi \pm \frac{\pi}{6}\)",
    r"\(t = (12n \pm 2)\) s",
    r"= 2 s, 10 s, 14 s ..................."))

at(8)

q(8, "Waves",
  p(r"Two men are walking along a horizontal straight line in the same direction. The man in front walks at a speed 1.0 ms<sup>&minus;1</sup> and the man behind walks at a speed 2.0 ms<sup>&minus;1</sup>. A third man is standing at a height 12 m above the same horizontal line such that all three men are in a vertical plane. The two walking men are blowing identical whistles which emit a sound of frequency 1430 Hz. The speed of sound in air is 330 ms<sup>&minus;1</sup>. At the instant, when the moving men are 10 m apart, the stationary man is equidistant from them. The frequency of beats in Hz, heard by the stationary man at this instant, is __________."),
  [], {"value": 5, "tolerance": 0},
  p(img(8, 8, (170, 340, 540, 520), "the stationary man O at height 12 m above the line, with sources S1 (speed 2 m/s) and S2 (speed 1 m/s) 5 m on either side of the foot of the perpendicular, the lines of sight making angle theta with the horizontal"),
    r"\(f_1 = f\left(\frac{v}{v - 2\cos\theta}\right)\), \(f_2 = f\left(\frac{v}{v + \cos\theta}\right)\)",
    r"Beat frequency \(= f_1 - f_2\)",
    r"\(= \frac{fv \times 3\cos\theta}{(v - 2\cos\theta)(v + \cos\theta)} \approx \frac{2f\cos\theta}{v} = 5\)"))

q(9, "System of Particles and Rotational Motion",
  p(r"A ring and a disc are initially at rest, side by side, at the top of an inclined plane which makes an angle \(60^\circ\) with the horizontal. They start to roll without slipping at the same instant of time along the shortest path. If the time difference between their reaching the ground is \((2 - \sqrt{3})/\sqrt{10}\) s, then the height of the top of the inclined plane, in metres, is __________. Take g = 10 ms<sup>&minus;2</sup>."),
  [], {"value": 0.75, "tolerance": 0.01},
  p(r"\(a_{cm} = \frac{g\sin\theta}{1 + \frac{K^2}{R^2}} = \frac{\frac{\sqrt{3}g}{2}}{1 + \frac{K^2}{R^2}}\)",
    r"\(a_{ring} = \frac{\frac{\sqrt{3}g}{2}}{1 + 1} = \frac{\sqrt{3}g}{4}\)",
    r"\(a_{disc} = \frac{\frac{\sqrt{3}g}{2}}{1 + \frac{1}{2}} = \frac{g}{\sqrt{3}}\)",
    r"\(t_{ring} = \sqrt{\frac{2 \cdot \frac{2h}{\sqrt{3}}}{\frac{\sqrt{3}g}{4}}} = \sqrt{\frac{4h}{\sqrt{3}} \cdot \frac{4}{\sqrt{3}g}} = \sqrt{\frac{16h}{3g}}\)",
    r"\(t_{disc} = \sqrt{\frac{2 \cdot \frac{2h}{\sqrt{3}}}{\frac{g}{\sqrt{3}}}} = \sqrt{\frac{4h}{\sqrt{3}} \cdot \frac{\sqrt{3}}{g}} = \sqrt{\frac{4h}{g}}\)",
    r"\(\Delta t = \sqrt{\frac{16h}{3g}} - \sqrt{\frac{4h}{g}} = \sqrt{\frac{h}{g}}\left(\sqrt{\frac{16}{3}} - \sqrt{4}\right) = \sqrt{\frac{h}{g}}\left(\frac{4}{\sqrt{3}} - 2\right)\)",
    r"\(= 2\sqrt{\frac{h}{g}}\left(\frac{2 - \sqrt{3}}{\sqrt{3}}\right) = 2\sqrt{\frac{h}{3}} = 1\)",
    r"\(= \sqrt{\frac{h}{3}} = \frac{1}{2} \Rightarrow h = \frac{3}{4} = 0.75\) m"))

at(9)

q(10, "Oscillations",
  p(r"A spring-block system is resting on a frictionless floor as shown in the figure. The spring constant is 2.0 Nm<sup>&minus;1</sup> and the mass of the block is 2.0 kg. Ignore the mass of the spring. Initially the spring is in an unstretched condition. Another block of mass 1.0 kg moving with a speed of 2.0 ms<sup>&minus;1</sup> collides elastically with the first block. The collision is such that the 2.0 kg block does not hit the wall. The distance, in metres, between the two blocks when the spring returns to its unstretched position for the first time after the collision is __________.",
    img(10, 9, (390, 640, 800, 800), "a 1 kg block moving right at 2 m/s towards a 2 kg block attached to a spring fixed to a wall on the right")),
  [], {"value": 2.09, "tolerance": 0.01},
  p(img(10, 9, (170, 825, 580, 1065), "the blocks just before the collision (1 kg moving right at 2 m/s) and just after it (1 kg moving left at V2, 2 kg moving right at V1)"),
    r"\(V_1 + V_2 = 2\) .....(1)",
    r"\(2V_1 - V_2 = 4\) .....(2)",
    r"\(3V_1 = 4 \Rightarrow V_1 = \frac{4}{3}\), \(V_2 = 2 - \frac{4}{3} = \frac{2}{3}\) m/s",
    r"\(\Delta t = \frac{T}{2} = \frac{2\pi}{2}\sqrt{\frac{2}{2}} = \pi\) sec.",
    r"Distance \(= \pi V_2 = \left(\frac{2}{3}\right)\left(\frac{22}{7}\right)\) m \(= \frac{44}{21}\) m = 2.09"))

at(10)

q(11, "Electrostatic Potential and Capacitance",
  p(r"Three identical capacitors \(C_1\), \(C_2\) and \(C_3\) have a capacitance of 1.0 \(\mu\)F each and they are uncharged initially. They are connected in a circuit as shown in the figure and \(C_1\) is then filled completely with a dielectric material of relative permittivity \(\varepsilon_r\). The cell electromotive force (emf) \(V_0\) = 8V. First the switch \(S_1\) is closed while the switch \(S_2\) is kept open. When the capacitor \(C_3\) is fully charged, \(S_1\) is opened and \(S_2\) is closed simultaneously. When all the capacitors reach equilibrium, the charge on \(C_3\) is found to be 5 \(\mu\)C. The value of \(\varepsilon_r\) = ______________.",
    img(11, 10, (370, 295, 820, 605), "a circuit with a battery V0 and switch S1 on the left, capacitors C1 (shaded, dielectric) and C2 in series with switch S2 in the middle branch, and C3 on the right")),
  [], {"value": 1.5, "tolerance": 0.01},
  p(img(11, 10, (170, 645, 600, 1054), "the circuit with S1 closed (C3 charged to V0 = 8 V) and the circuit after S1 is opened and S2 closed, with charges q, -q on C1 and C2 and CV0 - q, q on C3"),
    r"\(\frac{CV_0 - q}{C} - \frac{q}{\varepsilon_r C} - \frac{q}{C} = 0\)",
    r"\(\frac{CV_0 - q}{C} = 5\)",
    r"\(5 = \frac{q}{C}\left(1 + \frac{1}{\varepsilon_r}\right)\)",
    r"\(8C - q = 5C\)",
    r"\(= 3\left(1 + \frac{1}{\varepsilon_r}\right)\)",
    r"\(\Rightarrow q = 3C\)",
    r"\(\frac{5}{3} = 1 + \frac{1}{\varepsilon_r} \Rightarrow \frac{1}{\varepsilon_r} = \frac{2}{3}\)",
    r"\(\varepsilon_r = \frac{3}{2} = 1.5\)"))

at(11)

q(12, "Moving Charges and Magnetism",
  p(r"In the xy-plane, the region y &gt; 0 has a uniform magnetic field \(B_1\hat{k}\) and the region y &lt; 0 has another uniform magnetic field \(B_2\hat{k}\). A positively charged particle is projected from the origin along the positive y-axis with speed \(v_0 = \pi\) ms<sup>&minus;1</sup> at t = 0, as shown in the figure. Neglect gravity in this problem. Let t = T be the time when the particle crosses the x-axis from below for the first time. If \(B_2 = 4B_1\), the average speed of the particle, in ms<sup>&minus;1</sup>, along the x-axis in the time interval T is __________.",
    img(12, 11, (440, 278, 765, 620), "the xy-plane with the region y > 0 holding field B1 and the region y < 0 holding field B2; a particle starts at the origin with speed v0 = pi m/s along the +y axis")),
  [], {"value": 2, "tolerance": 0},
  p(r"If average speed is considered along x-axis",
    r"\(R_1 = \frac{mv_0}{qB_1}\), \(R_2 = \frac{mv_0}{qB_2} = \frac{mv_0}{4qB_1}\)",
    r"\(R_1 \gt R_2\)",
    r"distance along x-axis \(\Delta x = 2(R_1 + R_2) = \frac{5mv_0}{2qB_1}\)",
    r"Total time \(= \frac{\pi m}{qB_1} + \frac{\pi m}{qB_2} = \frac{\pi m}{qB_1} + \frac{\pi m}{4qB_1} = \frac{5\pi m}{4qB_1}\)",
    r"Magnitude of average speed \(= \frac{\frac{5mv_0}{2qB_1}}{\frac{5\pi m}{4qB_1}} = 2\) m/s"))

q(13, "Ray Optics and Optical Instruments",
  p(r"Sunlight of intensity 1.3 kWm<sup>&minus;2</sup> is incident normally on a thin convex lens of focal length 20 cm. Ignore the energy loss of light due to the lens and assume that the lens aperture size is much smaller than its focal length. The average intensity of light, in kWm<sup>&minus;2</sup>, at a distance 22 cm from the lens on the other side is __________."),
  [], {"value": 130, "tolerance": 0},
  p(img(13, 11, (170, 1150, 470, 1305), "parallel rays of intensity I0 falling on a convex lens, converging to the focus 20 cm away and then diverging to a screen 2 cm beyond the focus"),
    r"\(\frac{A_0'}{A_0} = \left(\frac{2}{20}\right)^2 = \frac{1}{100} \Rightarrow A_0' = \frac{A_0}{100}\)",
    r"\(\Rightarrow I_0' = \frac{I_0 A_0}{\frac{A_0}{100}} = 100 I_0 = 130\) kW/m<sup>2</sup>"))

at(12)

q(14, "Thermal Properties of Matter",
  p(r"Two conducting cylinders of equal length but different radii are connected in series between two heat baths kept at temperatures \(T_1\) = 300K and \(T_2\) = 100K, as shown in the figure. The radius of the bigger cylinder is twice that of the smaller one and the thermal conductivities of the materials of the smaller and the larger cylinders are \(K_1\) and \(K_2\) respectively. If the temperature at the junction of the two cylinders in the steady state is 200K, then \(K_1/K_2\) = __________.",
    img(14, 12, (275, 340, 915, 560), "two cylinders of equal length L joined in series between heat baths T1 (left) and T2 (right): the smaller cylinder of conductivity K1 and the bigger one of conductivity K2, surrounded by insulating material")),
  [], {"value": 4, "tolerance": 0},
  p(r"since rate of heat flow is same, we can say",
    r"\(\frac{300 - 200}{R_1} = \frac{200 - 100}{R_2}\)",
    r"\(R_1 = R_2 \Rightarrow \frac{L_1}{K_1 A_1} = \frac{L_2}{K_2 A_2}\)",
    r"\(\Rightarrow \frac{K_1}{K_2} = \frac{A_2}{A_1} = 4\)"))

q(15, "Units and Measurement",
  p(r"<b>Paragraph \"X\"</b>",
    r"In electromagnetic theory, the electric and magnetic phenomena are related to each other. Therefore, the dimensions of electric and magnetic quantities must also be related to each other. In the questions below, [E] and [B] stand for dimensions of electric and magnetic fields respectively, while \([\varepsilon_0]\) and \([\mu_0]\) stand for dimensions of the permittivity and permeability of free space respectively. [L] and [T] are dimensions of length and time respectively. All the quantities are given in SI units.",
    r"The relation between [E] and [B] is"),
  opts(r"[E] = [B] [L] [T]", r"[E] = [B] [L]<sup>&minus;1</sup> [T]", r"[E] = [B] [L] [T]<sup>&minus;1</sup>", r"[E] = [B] [L]<sup>&minus;1</sup> [T]<sup>&minus;1</sup>"),
  ["C"],
  p(r"In terms of dimension",
    r"qE = qvB",
    r"E = vB",
    r"\([E] = [B]\,[LT^{-1}]\)"))

at(13)

q(16, "Units and Measurement",
  p(r"<b>Paragraph \"X\"</b>",
    r"In electromagnetic theory, the electric and magnetic phenomena are related to each other. Therefore, the dimensions of electric and magnetic quantities must also be related to each other. In the questions below, [E] and [B] stand for dimensions of electric and magnetic fields respectively, while \([\varepsilon_0]\) and \([\mu_0]\) stand for dimensions of the permittivity and permeability of free space respectively. [L] and [T] are dimensions of length and time respectively. All the quantities are given in SI units.",
    r"The relation between \([\varepsilon_0]\) and \([\mu_0]\) is"),
  opts(r"\([\mu_0] = [\varepsilon_0][L]^2[T]^{-2}\)", r"\([\mu_0] = [\varepsilon_0][L]^{-2}[T]^2\)",
       r"\([\mu_0] = [\varepsilon_0]^{-1}[L]^2[T]^{-2}\)", r"\([\mu_0] = [\varepsilon_0]^{-1}[L]^{-2}[T]^2\)"),
  ["D"],
  p(r"\(C = \frac{1}{\sqrt{\mu_0 \varepsilon_0}}\)",
    r"\(C^2 = \frac{1}{\mu_0 \varepsilon_0}\)",
    r"\(\mu_0 = \varepsilon_0^{-1}\,C^{-2}\)",
    r"\([\mu_0] = [\varepsilon_0]^{-1}\,L^{-2}T^2\)"),
  note="The printed working has a slip (\"μ₀ = ε₀ . C²\"); corrected to μ₀ = 1/(ε₀C²), which gives the printed result and answer.")

q(17, "Units and Measurement",
  p(r"<b>Paragraph \"A\"</b>",
    r"If the measurement errors in all the independent quantities are known, then it is possible to determine the error in any dependent quantity. This is done by the use of series expansion and truncating the expansion at the first power of the error. For example, consider the relation z = x/y. If the errors in x, y and z are \(\Delta x\), \(\Delta y\) and \(\Delta z\), respectively, then",
    r"\[z \pm \Delta z = \frac{x + \Delta x}{y \pm \Delta y} = \frac{x}{y}\left(1 \pm \frac{\Delta x}{x}\right)\left(1 \pm \frac{\Delta y}{y}\right)^{-1}.\]",
    r"The series expansion for \(\left(1 \pm \frac{\Delta y}{y}\right)^{-1}\), to first power in \(\Delta y/y\), is \(1 \mp \left(\frac{\Delta y}{y}\right)\). The relative errors in independent variables are always added. So the error in z will be",
    r"\[\Delta z = z\left(\frac{\Delta x}{x} + \frac{\Delta y}{y}\right).\]",
    r"The above derivation makes the assumption that \(\Delta x/x \ll 1\), \(\Delta y/y \ll 1\). Therefore, the higher powers of these quantities are neglected.",
    r"Consider the ratio \(r = \frac{(1 - a)}{(1 + a)}\) to be determined by measuring a dimensionless quantity a. If the error in the measurement of a is \(\Delta a\) (\(\Delta a/a \ll 1\)), then what is the error \(\Delta r\) in determining r?"),
  opts(r"\(\frac{\Delta a}{(1 + a)^2}\)", r"\(\frac{2\Delta a}{(1 + a)^2}\)", r"\(\frac{2\Delta a}{(1 - a^2)}\)", r"\(\frac{2a\Delta a}{(1 - a^2)}\)"),
  ["B"],
  p(r"\(\frac{dr}{da} = \frac{(1 + a)(-1) - (1 - a)}{(1 + a)^2}\)",
    r"\(\Rightarrow dr = \frac{-2\,da}{(1 + a)^2}\)"))

at(14)

q(18, "Units and Measurement",
  p(r"<b>Paragraph \"A\"</b>",
    r"If the measurement errors in all the independent quantities are known, then it is possible to determine the error in any dependent quantity. This is done by the use of series expansion and truncating the expansion at the first power of the error. For example, consider the relation z = x/y. If the errors in x, y and z are \(\Delta x\), \(\Delta y\) and \(\Delta z\), respectively, then",
    r"\[z \pm \Delta z = \frac{x + \Delta x}{y \pm \Delta y} = \frac{x}{y}\left(1 \pm \frac{\Delta x}{x}\right)\left(1 \pm \frac{\Delta y}{y}\right)^{-1}.\]",
    r"The series expansion for \(\left(1 \pm \frac{\Delta y}{y}\right)^{-1}\), to first power in \(\Delta y/y\), is \(1 \mp \left(\frac{\Delta y}{y}\right)\). The relative errors in independent variables are always added. So the error in z will be",
    r"\[\Delta z = z\left(\frac{\Delta x}{x} + \frac{\Delta y}{y}\right).\]",
    r"The above derivation makes the assumption that \(\Delta x/x \ll 1\), \(\Delta y/y \ll 1\). Therefore, the higher powers of these quantities are neglected.",
    r"In an experiment the initial number of radioactive nuclei is 3000. It is found that \(1000 \pm 40\) nuclei decayed in the first 1.0 s. For \(|x| \ll 1\), \(\ell n(1 + x) = x\) up to first power in x. The error \(\Delta\lambda\), in the determination of the decay constant \(\lambda\), in s<sup>&minus;1</sup>, is"),
  opts("0.04", "0.03", "0.02", "0.01"),
  ["C"],
  p(r"\(N = N_0 e^{-\lambda t}\)",
    r"\(\ell n N = \ell n N_0 - \lambda t\)",
    r"differentiate w.r.t. \(\lambda\)",
    r"\(\frac{1}{N}\frac{dN}{d\lambda} = 0 - t\)",
    r"\(d\lambda = \frac{dN}{Nt} = \frac{40}{2000 \times 1} = 0.02\)"))

paper.save()
