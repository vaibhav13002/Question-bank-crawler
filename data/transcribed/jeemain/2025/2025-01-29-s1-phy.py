"""29 Jan 2025 Shift 1, Physics (Q26-Q50), from Resonance's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2025-01-29-s1-phy")
q, img, at = paper.q, paper.img, paper.at

at(2)

q(26, "Moving Charges and Magnetism",
  p("Consider a long straight wire of a circular cross-section (radius a) carrying a steady current i. The current is uniformly distributed across this cross-section. The distance from the centre of the wire's cross-section at which the magnetic field [inside the wire, outside the wire] is half of the maximum possible magnetic field, any where due to the wire, will be"),
  opts(r"\(\left[\frac{a}{2}, 2a\right]\)", r"\(\left[\frac{a}{4}, 2a\right]\)",
       r"\(\left[\frac{a}{2}, 3a\right]\)", r"\(\left[\frac{a}{4}, \frac{3a}{2}\right]\)"),
  ["A"],
  p(r"\(B_{in} = \frac{\mu_0 i}{2\pi R^2}(r) = \left(\frac{\mu_0 i}{2\pi R}\right)\left(\frac{1}{2}\right) \Rightarrow r = \frac{R}{2}\)",
    r"\(B_{out} = \frac{\mu_0 i}{2\pi r} = \left(\frac{\mu_0 i}{2\pi R}\right)\left(\frac{1}{2}\right) \Rightarrow r = 2R\)",
    "Answer will be (1)"))

q(27, "Alternating Current",
  p("Given below are two statements : one is labelled as Assertion (A) and the other is labelled as Reason (R).",
    r"<strong>Assertion (A) :</strong> Choke coil is simply a coil having a large inductance but a small resistance. Choke coils are used with fluorescent mercury-tube fittings. If household electric power is directly connected to a mercury tube, the tube will be damaged.",
    r"<strong>Reason (R) :</strong> By using the choke coil, the voltage across the tube is reduced by a factor \(\left(\frac{R}{\sqrt{R^2 + \omega^2 L^2}}\right)\), where \(\omega\) is frequency of the supply across resistor R and inductor L. If the choke coil were not used, the voltage across the resistor would be the same as the applied voltage.",
    "In the light of the above statements, choose the most appropriate answer from the options given below :"),
  opts("Both (A) and (R) are true and (R) is the correct explanation of (A)",
       "Both (A) and (R) are true but (R) is not the correct explanation of (A)",
       "(A) is false but (R) is true",
       "(A) is true but (R) is false"),
  ["A"],
  p(img(27, 2, (170, 900, 465, 1090), "choke coil L in series with tube-light R across an AC source v = v0 sin(wt)"),
    r"\(i_0 = \frac{v_0}{\sqrt{R^2 + (L\omega)^2}}\)",
    r"\(V_{tube} = V_R = i_0 R = \frac{v_0}{\sqrt{R^2 + (L\omega)^2}} \times R\)",
    r"If choke coil were not used, the voltage across tube light would be \(v_0\), and due to the large voltage, the tube light would be damaged.",
    r"If a choke coil is used along with the tube-light, the voltage across the tube-light decreases by a factor of \(\frac{R}{\sqrt{R^2 + (L\omega)^2}}\), so tube light will be safe.",
    "Answer is (1)"))

at(3)

q(28, "Motion in a Plane",
  p(r"Two projectiles are fired with same initial speed from same point on ground at angles of \((45^\circ - \alpha)\) and \((45^\circ + \alpha)\), respectively, with the horizontal direction. The ratio of their maximum heights attained is :"),
  opts(r"\(\frac{1 + \sin 2\alpha}{1 - \sin 2\alpha}\)", r"\(\frac{1 - \sin 2\alpha}{1 + \sin 2\alpha}\)",
       r"\(\frac{1 + \sin \alpha}{1 - \sin \alpha}\)", r"\(\frac{1 - \tan \alpha}{1 + \tan \alpha}\)"),
  ["B"],
  p(r"\(H_1 = \frac{u^2 \sin^2(45^\circ - \alpha)}{2g}\), \(H_2 = \frac{u^2 \sin^2(45^\circ + \alpha)}{2g}\)",
    r"\(\frac{H_1}{H_2} = \frac{\sin^2(45^\circ - \alpha)}{\sin^2(45^\circ + \alpha)} = \frac{1 - \cos(90^\circ - 2\alpha)}{1 - \cos(90^\circ + 2\alpha)} = \frac{1 - \sin 2\alpha}{1 + \sin 2\alpha}\)",
    "Ans. will be (2)"))

q(29, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p(img(29, 3, (170, 490, 530, 622), "inputs A and B feed a NAND gate and a NOR gate; their outputs feed a NAND gate giving Y"),
    "For the circuit shown above, equivalent GATE is :"),
  opts("NAND gate", "NOT gate", "AND gate", "OR gate"),
  ["D"],
  p(img(29, 3, (170, 745, 640, 925), "the same circuit annotated: NAND output = A-bar + B-bar, NOR output = A-bar.B-bar, final output = A + B"),
    r"\(\overline{A \cdot B} = \bar{A} + \bar{B}\), \(\overline{A + B} = \bar{A} \cdot \bar{B}\)",
    r"\((\bar{A} \cdot \bar{B}) \cdot (\bar{A} + \bar{B}) = \bar{A} \cdot \bar{B} + \bar{A} \cdot \bar{B} = \bar{A} \cdot \bar{B}\)",
    r"output \(= \overline{\bar{A} \cdot \bar{B}} = \bar{\bar{A}} + \bar{\bar{B}} = A + B\) = OR gate",
    "Ans. will be (4)"))

q(30, "Thermodynamics",
  p("The work done in an adiabatic change in an ideal gas depends upon only :"),
  opts("change in its specific heat", "change in its pressure",
       "change in its temperature", "change in its volume"),
  ["C"],
  p(r"\(Q = W + \Delta U\), for adiabatic process \(Q = 0\)",
    r"\(\Rightarrow W = -\Delta U\)",
    r"\(\Rightarrow W = -\left(n\left(\frac{f}{2}R\right)(T_f - T_i)\right) \propto\) change in temperature",
    "Ans. will be (3)"))

at(4)

q(31, "Electric Charges and Fields",
  p(r"An electric dipole of mass m, charge q, and length \(\ell\) is placed in a uniform electric field \(\vec{E} = E_0\hat{i}\). When the dipole is rotated slightly from its equilibrium position and released, the time period of its oscillations will be :"),
  opts(r"\(2\pi\sqrt{\frac{m\ell}{qE_0}}\)", r"\(2\pi\sqrt{\frac{m\ell}{2qE_0}}\)",
       r"\(\frac{1}{2\pi}\sqrt{\frac{2m\ell}{qE_0}}\)", r"\(\frac{1}{2\pi}\sqrt{\frac{m\ell}{2qE_0}}\)"),
  ["B"],
  p(img(31, 4, (165, 318, 515, 468), "dipole with masses m at each end inclined at angle theta to the uniform field E"),
    r"\(\tau_{net} = PE\sin\theta\)",
    r"\(\tau_{net} = -(PE)\theta\)",
    r"\(\tau_{net} = k\theta\)",
    r"\(T = 2\pi\sqrt{\frac{I_{cm}}{PE}} = 2\pi\sqrt{\frac{m\left(\frac{\ell}{2}\right)^2 + m\left(\frac{\ell}{2}\right)^2}{(q\ell)E_0}} = 2\pi\sqrt{\frac{m\ell}{2qE_0}}\)",
    "Ans. will be (2)"))

q(32, "Oscillations",
  p(r"Given below are two statements : one is labelled as <strong>Assertion (A)</strong> and the other is labelled as <strong>Reason (R)</strong>",
    r"<strong>Assertion (A) :</strong> Time period of a simple pendulum is longer at the top of a mountain than that at the base of the mountain.",
    r"<strong>Reason (R) :</strong> time period of a simple pendulum decreases with increasing value of acceleration due to gravity and vice-versa.",
    "In the light of the above statement, choose the most appropriate answer from the options given below :"),
  opts("(A) is false but (R) is true",
       "Both (A) and (R) are true and (R) is the correct explanation of (A)",
       "(A) is true but (R) is false",
       "Both (A) and (R) are true but (R) is not the correct explanation of (A)"),
  ["B"],
  p(r"\(T = 2\pi\sqrt{\frac{\ell}{g}} \Rightarrow T \propto \sqrt{\frac{1}{g}}\)",
    r"On mountains \(g \downarrow\)",
    r"\(\Rightarrow T \uparrow\), Answer will be (2)"))

at(5)

q(33, "Ray Optics and Optical Instruments",
  p(r"Let u and v be the distance of the object and the image from a lens of focal length f. The correct graphical representation of u and v for a convex lens when \(|u| \gt f\), is"),
  opts(img(33, 5, (215, 168, 425, 325), "graph 1: straight line rising from the dashed line u = f, v on vertical axis, u to the left"),
       img(33, 5, (650, 168, 860, 325), "graph 2: curve bending down to the u axis near u = f"),
       img(33, 5, (215, 340, 425, 495), "graph 3: v rising steeply to infinity as u approaches f, approaching f as u tends to infinity"),
       img(33, 5, (650, 340, 860, 495), "graph 4: U-shaped curve to the left of the dashed line")),
  ["C"],
  p(img(33, 5, (195, 535, 600, 715), "v against u: as u tends to f, v tends to plus infinity; as u tends to minus infinity, v tends to f"),
    "Answer will be (3)"))

q(34, "Electromagnetic Waves",
  p(r"Given below are two statements: one is labelled as <strong>Assertion (A)</strong> and the other is labelled as <strong>Reason (R).</strong>",
    r"<strong>Assertion (A) :</strong> Electromagnetic waves carry energy but not momentum.",
    r"<strong>Reason (R) :</strong> Mass of a photon is zero.",
    "In the light of the above statements, choose the most appropriate answer from the options given below :"),
  opts("Both (A) and (R) are true but (R) is not the correct explanation of (A)",
       "(A) is false but (R) is true",
       "Both (A) and (R) are true and (R) is the correct explanation of (A)",
       "(A) is true but (R) is false"),
  ["B"],
  p(r"\(E = \frac{hc}{\lambda}\), \(P = \frac{h}{\lambda}\)",
    "Photons have energy as well as momentum.",
    r"Although a photon has some equivalent mass according to \(E = m_{eq}c^2\), but rest mass of a photon is zero. Answer will be (2)"))

q(35, "Work, Energy and Power",
  p(r"A body of mass 'm' connected to massless and unstretchable string goes in vertical circle of radius 'R' under gravity g. The other end of the string is fixed at the centre of circle. If velocity at top of circular path is \(n\sqrt{gR}\), where, \(n \ge 1\), then ratio of kinetic energy of the body at bottom to that at top of the circle is"),
  opts(r"\(\frac{n^2}{n^2 + 4}\)", r"\(\frac{n}{n + 4}\)", r"\(\frac{n^2 + 4}{n^2}\)", r"\(\frac{n + 4}{n}\)"),
  ["C"],
  p(img(35, 6, (185, 155, 525, 380), "mass m moving in a vertical circle with speed u = n root(gR) at the top and v at the bottom"),
    r"\(v = \sqrt{u^2 + 2gh} = \sqrt{n^2(gR) + 2g(2R)}\)",
    r"\(v = \sqrt{n^2 + 4}\sqrt{gR}\)",
    r"\(\frac{\frac{1}{2}mv^2}{\frac{1}{2}mu^2} = \frac{\frac{1}{2}m(n^2 + 4)gR}{\frac{1}{2}m(n^2)gR} = \frac{n^2 + 4}{n^2}\)",
    "Answer will be (3)"))

at(6)

q(36, "Dual Nature of Radiation and Matter",
  p(r"Given below are two statements: one is labelled as <strong>Assertion (A)</strong> and the other is labelled as <strong>Reason (R).</strong>",
    r"<strong>Assertion (A) :</strong> Emission of electrons in photoelectric effect can be suppressed by applying a sufficiently negative electron potential to the photo-emissive substance.",
    r"<strong>Reason (R) :</strong> A negative electric potential, which stops the emission of electrons from the surface of a photoemissive substance, varies linearly with frequency of incident radiation.",
    "In the light of the above statements, choose the most appropriate answer from the options given below :"),
  opts("Both (A) and (R) are true and (R) is the correct explanation of (A)",
       "Both (A) and (R) true but (R) is not the correct explanation of (A)",
       "(A) is false but (R) is true",
       "(A) is true but (R) is false"),
  ["B"],
  p(r"If the opposing potential of \(V_{st}\) is applied, the electrons will return back to the emitter plate.",
    r"\(eV_{st} = KE_{max} = h\nu - \phi\)",
    r"\(V_{st} = \frac{h}{e}\left(\nu - \frac{\phi}{h}\right) \Rightarrow V_{st}\) varies linearly with the frequency of the incident light",
    "Answer will be (2)"))

q(37, "Units and Measurement",
  p("The pair of physical quantities not having same dimensions is :"),
  opts("Angular momentum and Planck's constant", "torque and energy",
       "Pressure and Young's modulus", "Surface tension and impulse"),
  ["D"],
  p(r"\(F = T\ell \Rightarrow T = \frac{F}{\ell} = \frac{M^1L^1T^{-2}}{L} = M^1L^0T^{-2}\)",
    r"\(J = F\Delta t = (M^1L^1T^{-2})(T) = M^1L^1T^{-1}\)",
    "Answer will be (4)"))

at(7)

q(38, "Electric Charges and Fields",
  p(r"Match <strong>List-I</strong> with <strong>List-II</strong>",
    r"<table><tr><th colspan='2'>List-I</th><th colspan='2'>List-II</th></tr>"
    r"<tr><td>(A)</td><td>Electric field inside (distance r \(\gt\) 0 from centre) of a uniformly charged spherical shell with surface charge density \(\sigma\), and radius R,</td><td>(I)</td><td>\(\sigma/\varepsilon_0\)</td></tr>"
    r"<tr><td>(B)</td><td>Electric field at distance r \(\gt\) 0 from a uniformly charged infinite plane sheet with surface charge density \(\sigma\).</td><td>(II)</td><td>\(\sigma/2\varepsilon_0\)</td></tr>"
    r"<tr><td>(C)</td><td>Electric field outside (distance r \(\gt\) 0) from centre of a uniformly charged spherical shell with surface charge density \(\sigma\), and radius R,</td><td>(III)</td><td>0</td></tr>"
    r"<tr><td>(D)</td><td>Electric field between 2 oppositely charged infinite plane parallel sheets with uniform surface charge density \(\sigma\).</td><td>(IV)</td><td>\(\frac{\sigma}{\varepsilon_0 r^2}\)</td></tr></table>",
    "Choose the correct answer from the options given below :"),
  opts("(A)-(III), (B)-(II), (C)-(IV), (D)-(I)", "(A)-(II), (B)-(I), (C)-(IV), (D)-(III)",
       "(A)-(IV), (B)-(I), (C)-(III), (D)-(II)", "(A)-(IV), (B)-(II), (C)-(III), (D)-(I)"),
  ["A"],
  p(r"\((E_{in})_{\text{Hollow sphere}} = 0\)",
    r"\((E)_{\text{plate}} = \frac{\sigma}{2\varepsilon_0}\)",
    r"\((E_{out})_{\text{Hollow sphere}} = \frac{KQ}{r^2} = \frac{1}{4\pi\varepsilon_0}\frac{(\sigma)(4\pi R^2)}{r^2} = \frac{\sigma R^2}{\varepsilon_0 r^2}\)",
    r"E between the plates \(= \frac{\sigma}{2\varepsilon_0} + \frac{\sigma}{2\varepsilon_0} = \frac{\sigma}{\varepsilon_0}\)",
    "correct answer will be (1)"))

q(39, "Electromagnetic Induction",
  p(r"A coil of area A and N turns is rotating with angular velocity \(\omega\) in a uniform magnetic field \(\vec{B}\) about an axis perpendicular to \(\vec{B}\). Magnetic flux \(\phi\) and induced emf \(\varepsilon\) across it, at an instant when \(\vec{B}\) is parallel to the plane of coil, are :"),
  opts(r"\(\phi = AB\), \(\varepsilon = NAB\omega\)", r"\(\phi = 0\), \(\varepsilon = 0\)",
       r"\(\phi = 0\), \(\varepsilon = NAB\omega\)", r"\(\phi = AB\), \(\varepsilon = 0\)"),
  ["C"],
  p(img(39, 7, (170, 1165, 465, 1312), "field lines parallel to the plane of a rectangular coil"),
    r"When the plane of the armature is parallel to \(\vec{B}\), \(\phi = 0\)",
    r"(emf) = Maximum = \(NBA\omega\)",
    "Answer will be (3)"))

at(8)

q(40, "Electromagnetic Induction",
  p(r"Consider \(I_1\) and \(I_2\) are the current flowing simultaneously in two nearby coils 1 & 2, respectively. If \(L_1\) = self inductance of coil 1, \(M_{12}\) = mutual inductance of coil 1 with respect to coil 2, then the value of induced emf in coil 1 will be"),
  opts(r"\(\varepsilon_1 = -L_1\frac{dI_1}{dt} + M_{12}\frac{dI_2}{dt}\)",
       r"\(\varepsilon_1 = -L_1\frac{dI_1}{dt} + M_{12}\frac{dI_2}{dt}\)",
       r"\(\varepsilon_1 = -L_1\frac{dI_1}{dt} - M_{12}\frac{dI_1}{dt}\)",
       r"\(\varepsilon_1 = -L_1\frac{dI_2}{dt} - M_{12}\frac{dI_1}{dt}\)"),
  ["B"],
  p(r"\((emf_1)_{net}\) = self emf + mutual emf",
    r"\((emf_1) = -L_1\frac{dI_1}{dt} - M_{12}\frac{dI_2}{dt}\)",
    img(40, 8, (170, 455, 418, 532), "coils L1 and L2 connected so that current I flows through them in opposite senses"),
    r"\((emf_1)_{net}\) = self emf \(-\) mutual emf",
    r"\(= \left(-L_1\frac{dI_1}{dt}\right) - \left(-M_{12}\frac{dI_2}{dt}\right)\)",
    r"\(= -L_1\frac{dI_1}{dt} + M_{12}\frac{dI_2}{dt}\)",
    "Answer should be (2)"),
  status="NEEDS_REVIEW",
  note="Options (1) and (2) are printed identically in the Resonance PDF (both -L1 dI1/dt + M12 dI2/dt); the original option (1) was probably -L1 dI1/dt - M12 dI2/dt, the standard result. Resonance keys (2) by assuming opposite winding. Verify options and NTA key against the official paper.")

q(41, "Units and Measurement",
  p(r"The expression given below shows the variation of velocity (v) with time (t), \(v = At^2 + \frac{Bt}{C + t}\). The dimension of ABC is :"),
  opts(r"\([M^0L^2T^{-2}]\)", r"\([M^0L^1T^{-3}]\)", r"\([M^0L^1T^{-2}]\)", r"\([M^0L^2T^{-3}]\)"),
  ["D"],
  p(r"\(v = At^2 + \frac{Bt}{C + t}\)",
    r"\([v] = At^2 \Rightarrow \frac{L}{T} = [A]T^2 \Rightarrow [A] = \frac{L}{T^3}\)",
    r"\([C] = T\), \([v] = \frac{Bt}{C + t} \Rightarrow \frac{L}{T} = \frac{[B]T}{T}\)",
    r"\([B] = \frac{L}{T}\)",
    r"\([A][B][C] = \left(\frac{L}{T^3}\right)\left(\frac{L}{T}\right)(T) = M^0L^2T^{-3}\)",
    "Answer will be (4)"))

at(9)

q(42, "Ray Optics and Optical Instruments",
  p(r"At the interface between two materials having refractive indices \(n_1\) and \(n_2\), the critical angle for reflection of an em wave is \(\theta_{1C}\). The \(n_2\) material is replaced by another material having refractive index \(n_3\), such that the critical angle at the interface between \(n_1\) and \(n_3\) material is \(\theta_{2C}\). If \(n_3 \gt n_2 \gt n_1\); \(\frac{n_2}{n_3} = \frac{2}{5}\) and \(\sin\theta_{2C} - \sin\theta_{1C} = \frac{1}{2}\), then \(\theta_{1C}\) is"),
  opts(r"\(\sin^{-1}\left(\frac{1}{6n_1}\right)\)", r"\(\sin^{-1}\left(\frac{1}{3n_1}\right)\)",
       r"\(\sin^{-1}\left(\frac{2}{3n_1}\right)\)", r"\(\sin^{-1}\left(\frac{5}{6n_1}\right)\)"),
  ["B"],
  p(r"\(\sin\theta_{1C} = \frac{n_1}{n_2}\)",
    r"\(\sin\theta_{2C} = \frac{n_1}{n_3}\)",
    r"\(\sin\theta_{2C} - \sin\theta_{1C} = \frac{1}{2}\)",
    r"\(\frac{\sin\theta_{2C}}{\sin\theta_{1C}} = \frac{n_1}{n_3} \times \frac{n_2}{n_1} = \frac{n_2}{n_3} = \frac{2}{5}\)",
    r"\(5\sin\theta_{2C} = 2\sin\theta_{1C}\)",
    r"\(\frac{2}{5}\sin\theta_{1C} - \sin\theta_{1C} = \frac{1}{2}\)",
    r"\(\theta_{1C} = \sin^{-1}\left(-\frac{5}{6}\right)\), which is nonsense, so the question should be Bonus."),
  status="NEEDS_REVIEW",
  key="NTA answer as quoted by Resonance (Resonance's own answer: Bonus)",
  note="Self-contradictory: with n3 > n2 > n1, sin(theta2C) = n1/n3 < sin(theta1C) = n1/n2, so sin(theta2C) - sin(theta1C) cannot be +1/2 (gives sin(theta1C) = -5/6). Only by inverting the ratio (sin theta2C/sin theta1C = 5/2) does one get sin(theta1C) = 1/3, close to NTA's option (2) but without the n1. Not settleable.")

q(43, "Work, Energy and Power",
  p("As shown below, bob A of a pendulum having massless string of length 'R' is released from 60° to the vertical. It hits another bob B of half the mass that is at rest on a friction less table in the centre. Assuming elastic collision, the magnitude of the velocity of bob A after the collision will be (take g as acceleration due to gravity.)",
    img(43, 9, (478, 975, 700, 1212), "pendulum bob A of mass m on a string of length l released at 60 degrees to the vertical; bob B of mass m/2 rests on the table directly below the support")),
  opts(r"\(\frac{1}{3}\sqrt{Rg}\)", r"\(\frac{4}{3}\sqrt{Rg}\)", r"\(\frac{2}{3}\sqrt{Rg}\)", r"\(\sqrt{Rg}\)"),
  ["A"],
  p(r"\(V_A = \sqrt{2gh} = \sqrt{2gR(1 - \cos 60^\circ)} = \sqrt{gR}\)",
    img(43, 10, (185, 178, 765, 252), "before: m moving with root(gR) towards m/2 at rest; after (e = 1): m/2 moves with V2, m with V1"),
    r"\(0 + m\sqrt{gR} = \left(\frac{m}{2}\right)v_2 + mv_1\) ......(1)",
    r"\(e = \frac{v_2 - v_1}{\sqrt{gR}} = 1\) .....(2)",
    r"Solving \(v_1 = \frac{1}{3}\sqrt{gR}\), Answer will be (1)"))

at(10)

q(44, "Dual Nature of Radiation and Matter",
  p(r"If \(\lambda\) and K are de Broglie wavelength and kinetic energy, respectively, of a particle with constant mass. The correct graphical representation for particle will be."),
  opts(img(44, 10, (195, 533, 440, 712), "1/K against lambda: curve from the origin, concave up"),
       img(44, 10, (630, 533, 870, 712), "1/K against lambda: decreasing curve"),
       img(44, 10, (195, 728, 440, 907), "1/K against lambda: straight line through the origin"),
       img(44, 10, (630, 728, 870, 907), "1/K against lambda: curve from the origin, concave down")),
  ["A"],
  p(img(44, 10, (185, 955, 425, 1180), "1/KE against lambda: parabola y proportional to x squared"),
    r"\(\lambda = \frac{h}{p} = \frac{h}{\sqrt{2m(KE)}}\)",
    r"\(\lambda \propto \frac{1}{\sqrt{KE}} \Rightarrow \frac{1}{KE} \propto \lambda^2\)",
    "Answer will be (1)"))

at(11)

q(45, "Mechanical Properties of Solids",
  p(r"The fractional compression \(\left(\frac{\Delta V}{V}\right)\) of water at the depth of 2.5 km below the sea level is ______ %. Given, the Bulk modulus of water = \(2 \times 10^9\) N m<sup>−2</sup>, density of water = \(10^3\) kg m<sup>−3</sup>, acceleration due to gravity = g = 10 m s<sup>−2</sup>."),
  opts("1.25", "1.0", "1.5", "1.75"),
  ["A"],
  p(r"\(\Delta P = (B)\left(\frac{\Delta V}{V}\right) \Rightarrow \rho gh = (B)\left(\frac{\Delta V}{V}\right)\)",
    r"\(\frac{\Delta V}{V} = \frac{\rho gh}{B} = \frac{10^3(10)(2.5 \times 10^3)}{2 \times 10^9} \times 100\% = 1.25\%\)",
    "Answer will be (1)"))

q(46, "Mechanical Properties of Fluids",
  p("In a hydraulic lift, the surface area of the input piston is 6 cm<sup>2</sup> and that of the output piston is 1500 cm<sup>2</sup>. If 100 N force is applied to the input piston to raise the output piston by 20 cm, then the work done is ______ kJ."),
  [], {"value": 5, "tolerance": 0},
  p(r"\(\frac{F_1}{F_2} = \frac{A_1}{A_2} \Rightarrow \frac{100}{F_2} = \frac{6}{1500} \Rightarrow F_2 = 25 \times 10^3\) N",
    r"\(S_2 = 0.2\) m",
    r"\(W = F_1S_1\) or \(F_2S_2 = (25 \times 10^3)(0.2)\)",
    r"\(W = 5 \times 10^3\) J = 5 kJ, Answer is (5)"))

q(47, "Ray Optics and Optical Instruments",
  p(r"Two light beams fall on a transparent material block at point 1 and 2 with angle \(\theta_1\) and \(\theta_2\), respectively, as shown in figure. After refraction, the beams intersect at point 3 which is exactly on the interface at other end of the block. Given : the distance between 1 and 2, \(d = 4\sqrt{3}\) cm and \(\theta_1 = \theta_2 = \cos^{-1}\left(\frac{n_2}{2n_1}\right)\), where refractive index of the block \(n_2\) \(\gt\) refractive index of the outside medium \(n_1\), then the thickness of the block is ______ cm.",
    img(47, 11, (518, 838, 672, 977), "two beams strike the top face of a block of index n2 at points 1 and 2 a distance d apart, making angles theta1 and theta2 with the surface; point 3 is at the middle of the bottom face")),
  [], {"value": 6, "tolerance": 0},
  p(img(47, 11, (185, 1040, 462, 1200), "refracted rays from the two entry points 2 root3 cm from the centre meeting at the bottom face, block thickness h"),
    r"\(n_1\sin i = n_2\sin r\)",
    r"\(n_1\sin(90^\circ - \theta) = n_2\sin r \Rightarrow \frac{n_1}{n_2}\cos\theta = \sin r\)",
    r"\(\sin r = \left(\frac{n_1}{n_2}\right)\left(\frac{n_2}{2n_1}\right) = \frac{1}{2} \Rightarrow r = 30^\circ\)",
    r"\(h = 2\sqrt{3}\cot 30^\circ = 6\) cm, Answer will be (6)"))

at(12)

q(48, "Motion in a Plane",
  p(r"The maximum speed of a boat in still water is 27 km/h. Now this boat is moving downstream in a river flowing at 9 km/h. A man in the boat throws a ball vertically upwards with speed of 10 m/s. Range of the ball as observed by an observer at rest on the river bank, is ______ cm. (take g = 10 m/s<sup>2</sup>)"),
  [], {"value": 2000, "tolerance": 0},
  p(img(48, 12, (190, 285, 715, 512), "boat moving downstream with net speed 27 + 9 = 36 km/h = 10 m/s, ball thrown up with relative speed 10 m/s, river speed 9 km/h"),
    r"\(R = \frac{2u_xu_y}{g} = \frac{2(10)(10)}{10} = 20\) m = 2000 cm",
    "Answer will be 2000"),
  note="Checked: the PDF's 'Ans. 9' is a misprint; its own solution and our working give R = 2(10)(10)/10 = 20 m = 2000 cm")

q(49, "Kinetic Theory",
  p(r"A container of fixed volume contains a gas at 27°C. To double the pressure of the gas, the temperature of gas should be raised to ______ °C."),
  [], {"value": 327, "tolerance": 0},
  p(r"Volume = constant \(\Rightarrow T \propto P\)",
    r"\(P \rightarrow\) 2 times \(\Rightarrow T \rightarrow\) 2 times",
    r"\(T_f = (300\ \text{K}) \times 2 = 600\ \text{K} = 327^\circ\text{C}\)"))

q(50, "System of Particles and Rotational Motion",
  p(r"The coordinates of a particle with respect to origin in a given reference frame is (1, 1, 1) meters. If a force of \(\vec{F} = \hat{i} - \hat{j} + \hat{k}\) acts on the particle, then the magnitude of torque (with respect to origin) in z-direction is ______"),
  [], {"value": 2, "tolerance": 0},
  p(r"\(\vec{\tau} = \vec{r} \times \vec{F} = (1\hat{i} + 1\hat{j} + 1\hat{k}) \times (1\hat{i} - 1\hat{j} + 1\hat{k})\)",
    r"\(\vec{\tau} = \begin{vmatrix} \hat{i} & \hat{j} & \hat{k} \\ 1 & 1 & 1 \\ 1 & -1 & 1 \end{vmatrix} = 2\hat{i} + 0\hat{j} - 2\hat{k}\)",
    r"Magnitude of the z-component of torque = 2"))

paper.save()
