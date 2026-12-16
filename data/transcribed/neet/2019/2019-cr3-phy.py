"""NEET (UG) 2019 (5 May), code R3, Physics (Q1 - Q45 as printed), from Resonance's paper with answers and solutions."""
from transcribe.kit import Paper, opts, p

paper = Paper("2019-cr3-phy")
q, img, at = paper.q, paper.img, paper.at

at(2)

q(1, "Oscillations",
  p(r"The displacement of a particle executing simple harmonic motion is given by \(y = A_0 + A\sin\omega t + B\cos\omega t\). Then the amplitude of its oscillation is given by"),
  opts(r"\(A + B\)", r"\(A_0 + \sqrt{A^2 + B^2}\)", r"\(\sqrt{A^2 + B^2}\)", r"\(\sqrt{A_0^2 + (A + B)^2}\)"),
  ["C"],
  p(r"\(y = A_0 + A\sin\omega t + B\cos\omega t\)",
    r"Hence 2 SHM's are super imposed with phase difference of \(\frac{\pi}{2}\)",
    r"Amplitude = \(\sqrt{A^2 + B^2 + 2AB\cos\Delta\phi}\)",
    r"\(\Delta\phi = \frac{\pi}{2}\), amplitude \(= \sqrt{A^2 + B^2}\)"))

q(2, "Electromagnetic Induction",
  p("In which of the following devices, the eddy current effect is not used?"),
  opts("electric heater", "induction furnace", "magnetic braking in train", "electromagnet"),
  ["A"],
  p("Electric heater"))

q(3, "Oscillations",
  p("Average velocity of a particle executing SHM in one complete vibration is :"),
  opts("zero", r"\(\frac{A\omega}{2}\)", r"\(A\omega\)", r"\(\frac{A\omega^2}{2}\)"),
  ["A"],
  p("As displacement in one complete vibration is zero, therefore average velocity is zero"))

q(4, "Motion in a Plane",
  p("The speed of a swimmer in still water is 20 m/s. The speed of river water is 10 m/s and due east. If he is standing on the south bank and wishes to cross the river along the shortest path the angle at which he should make his stroke w.r.t. north is given by :-"),
  opts(r"\(45^\circ\) west", r"\(30^\circ\) west", r"\(0^\circ\)", r"\(60^\circ\) west"),
  ["B"],
  p(img(4, 3, (170, 100, 700, 270), "a swimmer's velocity of 20 m/s directed at angle theta west of north, with the river flowing east at 10 m/s and 20 sin theta directed west; compass N, S, E, W"),
    "For shortest path, velocity along river flow is zero.",
    r"\(20\sin\theta = 10 \Rightarrow \sin\theta = \frac{10}{20} = \frac{1}{2}\)",
    r"\(\theta = 30^\circ\) West"))

at(3)

q(5, "Current Electricity",
  p("In the circuits shown below, the readings of the voltmeters and the ammeters will be:",
    img(5, 3, (170, 495, 800, 760), "circuit 1: a 10 ohm resistor with a voltmeter V1 across it, an ammeter A1 and a 10 V cell in series; circuit 2: a 10 ohm resistor in parallel with another 10 ohm resistor in series with voltmeter V2, an ammeter A2 and a 10 V cell")),
  opts(r"\(V_2 > V_1\) and \(i_1 > i_2\)", r"\(V_2 > V_1\) and \(i_1 = i_2\)", r"\(V_1 = V_2\) and \(i_1 > i_2\)", r"\(V_1 = V_2\) and \(i_1 = i_2\)"),
  ["D"],
  p(r"Resistance for ideal voltmeter = \(\infty\)",
    "Resistance for ideal ammeter = 0",
    "For 1st circuit",
    r"\(\frac{1}{R_{eq}} = \frac{1}{R_1} + \frac{1}{R_2} = \frac{1}{10} + \frac{1}{\infty} = \frac{1}{10} + 0\)",
    r"\(R_{eq} = 10\ \Omega\)",
    r"\(i_1 = \frac{V}{R} = \frac{10}{10} = 1\) A",
    r"\(V_1 = 10\) V",
    "In 2nd circuit",
    r"\(\frac{1}{R_{eq}} = \frac{1}{10} + \frac{1}{10 + \infty} = \frac{1}{10} + 0\)",
    r"\(R_{eq} = 10\ \Omega\)",
    r"\(i_2 = \frac{10}{10} = 1\) A",
    r"\(V_2 = 10\) V"))

at(4)

q(6, "Thermal Properties of Matter",
  p(r"A copper rod of 88 cm and an aluminium rod of unknown length have their increase in length independent of increase in temperature. The length of aluminium rod is (\(\alpha_{Cu} = 1.7 \times 10^{-5}\ \mathrm{K^{-1}}\) and \(\alpha_{Al} = 2.2 \times 10^{-5}\ \mathrm{K^{-1}}\))"),
  opts("68 cm", "6.8 cm", "113.9 cm", "88 cm"),
  ["A"],
  p(r"\(\ell^1_{Cu} = \ell_{Cu}(1 + \alpha_{Cu}\Delta T)\) ....(i)",
    r"\(\ell^1_{Al} = \ell_{Al}(1 + \alpha_{Al}\Delta T)\) .....(ii)",
    "Equation (2) – equation (1)",
    r"\(\ell^1_{Al} - \ell^1_{Cu} = \ell_{Al} + \ell_{Al}\alpha_{Al}\Delta T - (\ell_{Cu} + \ell_{Cu}\alpha_{Cu}\Delta T)\)",
    r"\(\ell^1_{Al} - \ell^1_{Cu} = \ell_{Al} - \ell_{Cu} + (\ell_{Al}\alpha_{Al} - \ell_{Cu}\alpha_{Cu})\Delta T\)",
    "When increase in length does not depend on temperature,",
    r"\(\alpha_{Cu}\ell_{Cu} = \alpha_{Al}\ell_{Al}\)",
    r"\(1.7 \times 10^{-5} \times 88 = 2.2 \times 10^{-5} \times \ell_{Al}\)",
    r"\(\ell_{Al} = 68\) cm"))

at(5)

q(7, "Thermal Properties of Matter",
  p("The unit of thermal conductivity is :"),
  opts(r"\(\mathrm{W\,m^{-1}\,K^{-1}}\)", r"\(\mathrm{J\,m\,K^{-1}}\)", r"\(\mathrm{J\,m^{-1}\,K^{-1}}\)", r"\(\mathrm{W\,m\,K^{-1}}\)"),
  ["A"],
  p(r"\(H = \frac{(k)A(T_2 - T_1)}{\ell}\)",
    r"\((k) = (H)\left(\frac{\ell}{A}\right)\frac{1}{[T_2 - T_1]}\)",
    r"\(k = \mathrm{W}\,\frac{1}{m}\,\frac{1}{K}\)",
    r"\(K = \mathrm{W\,m^{-1}\,K^{-1}}\)"))

q(8, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p("For a p-type semiconductor, which of the following statements is true?"),
  opts("Electrons are the majority carriers and pentavalent atoms are the dopants.",
       "Electrons are the majority carriers and trivalent atoms are the dopants.",
       "Holes are the majority carriers and trivalent atoms are the dopants.",
       "Holes are the majority carriers and pentavalent atoms are the dopants."),
  ["C"],
  p("In a p-type semiconductor holes are the majority carriers; to create holes, trivalent impurities (Al, Ga, B) are added."))

q(9, "Moving Charges and Magnetism",
  p("A cylindrical conductor of radius R is carrying constant current. The plot of the magnitude of the magnetic field, B with the distance, d from the centre of the conductor, is correctly represented by the figure :"),
  opts(img(9, 5, (205, 1095, 420, 1285), "option 1: B rises linearly from zero up to d = R and then stays constant"),
       img(9, 5, (640, 1095, 840, 1285), "option 2: B constant from d = 0 to d = R and then falls off as 1/d"),
       img(9, 5, (205, 1290, 420, 1490), "option 3: B zero up to d = R, then jumps to a maximum and falls off as 1/d"),
       img(9, 5, (640, 1290, 840, 1490), "option 4: B rises linearly from zero up to d = R and then falls off as 1/d")),
  ["D"],
  p("From Ampere's circuital law",
    r"\(\oint \vec{B}\cdot d\vec{\ell} = \mu_0 I'\ \Rightarrow\ I' = \frac{I}{\pi R^2} \times \pi r^2\)",
    r"\(B\,2\pi r = \mu_0 \frac{I}{\pi R^2} \times \pi r^2\)",
    r"\(B = \frac{\mu_0 I}{2\pi R^2}\,r\)",
    r"\(B_{inside} \propto r\)",
    r"\(B_{outside}:\ \oint \vec{B}\cdot d\vec{\ell} = \mu_0 I\)",
    r"\(B\,2\pi r = \mu_0 I\)",
    r"\(B = \frac{\mu_0 I}{2\pi r}\)",
    r"\(B \propto \frac{1}{r}\)"))

q(10, "Work, Energy and Power",
  p("Body A of mass 4 m moving with speed u collides with another body B of mass 2 m at rest the collision is head on and elastic in nature. After the collision the fraction of energy lost by colliding body A is :"),
  opts(r"\(\frac{5}{9}\)", r"\(\frac{1}{9}\)", r"\(\frac{8}{9}\)", r"\(\frac{4}{9}\)"),
  ["C"],
  p("Energy transferred to B = fraction of energy lost by A (initial energy of B = zero)",
    "Final velocity of B",
    r"\(V_B = \left(\frac{M_2 - M_1}{M_1 + M_2}\right)u_2 + \frac{2M_1u_1}{M_1 + M_2}\)",
    r"\(M_1 = 4M,\ u_1 = u,\ M_2 = 2M,\ u_2 = 0\)",
    r"\(V_B = \frac{2(4M)u}{6M} = \frac{4}{3}u\)",
    r"\(\frac{\frac{1}{2}M_2V_B^2}{\frac{1}{2}M_1u_1^2} = \frac{\frac{1}{2}2M\left(\frac{4}{3}\right)^2u^2}{\frac{1}{2}4Mu^2}\)",
    r"Fraction of energy lost \(= \frac{8}{9}\)"))
