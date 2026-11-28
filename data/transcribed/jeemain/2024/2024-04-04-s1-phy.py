"""4 Apr 2024 Shift 1, Physics (Q1-Q30), from Career Point's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2024-04-04-s1-phy")
q, img, at = paper.q, paper.img, paper.at

at(1)

q(1, "Moving Charges and Magnetism",
  p("An electron is projected with uniform velocity along the axis inside a current carrying long solenoid. Then :"),
  opts("the electron will be accelerated along the axis.",
       "the electron will continue to move with uniform velocity along the axis of the solenoid.",
       "the electron path will be circular about the axis.",
       r"the electron will experience a force at \(45^\circ\) to the axis and execute a helical path."),
  ["B"],
  p(img(1, 1, (185, 635, 470, 835), "an electron e moving with velocity v to the right along the axis, parallel to the uniform magnetic field lines B of the solenoid, which also point to the right"),
    r"Since \(\vec{v} \parallel \vec{B}\) so force on electron due to magnetic field is zero. So it will move along axis with uniform velocity."))

q(2, "Electromagnetic Waves",
  p(r"The electric field in an electromagnetic wave is given by \(\vec{E} = \hat{i}\,40\cos\omega\left(t - \frac{z}{c}\right)\ \text{NC}^{-1}\). The magnetic field induction of this wave is (in SI unit) :"),
  opts(r"\(\vec{B} = \hat{i}\,\frac{40}{c}\cos\omega\left(t - \frac{z}{c}\right)\)",
       r"\(\vec{B} = \hat{j}\,40\cos\omega\left(t - \frac{z}{c}\right)\)",
       r"\(\vec{B} = \hat{k}\,\frac{40}{c}\cos\omega\left(t - \frac{z}{c}\right)\)",
       r"\(\vec{B} = \hat{j}\,\frac{40}{c}\cos\omega\left(t - \frac{z}{c}\right)\)"),
  ["D"],
  p(r"\(\vec{E} = \hat{i}\,40\cos\omega\left(t - \frac{z}{c}\right)\)",
    r"\(\vec{E}\) is along +x direction",
    r"\(\vec{v}\) is along +z direction",
    r"So direction of \(\vec{B}\) will be along +y and magnitude of B will be \(\frac{E}{c}\)",
    r"So answer is \(\frac{40}{c}\cos\omega\left(t - \frac{z}{c}\right)\hat{j}\)"))

at(2)

q(3, "Nuclei",
  p(r"Which of the following nuclear fragments corresponding to nuclear fission between neutron \(\left({}^{1}_{0}\mathrm{n}\right)\) and uranium isotope \(\left({}^{235}_{92}\mathrm{U}\right)\) is correct :"),
  opts(r"\({}^{144}_{56}\mathrm{Ba} + {}^{89}_{36}\mathrm{Kr} + 4\,{}^{1}_{0}\mathrm{n}\)",
       r"\({}^{140}_{56}\mathrm{Xe} + {}^{94}_{38}\mathrm{Sr} + 3\,{}^{1}_{0}\mathrm{n}\)",
       r"\({}^{153}_{51}\mathrm{Sb} + {}^{99}_{41}\mathrm{Nb} + 3\,{}^{1}_{0}\mathrm{n}\)",
       r"\({}^{144}_{56}\mathrm{Ba} + {}^{89}_{36}\mathrm{Kr} + 3\,{}^{1}_{0}\mathrm{n}\)"),
  ["D"],
  p("Balancing mass number and atomic number",
    r"\({}^{235}_{92}\mathrm{U} + {}^{1}_{0}\mathrm{n} \rightarrow {}^{144}_{56}\mathrm{Ba} + {}^{89}_{36}\mathrm{Kr} + 3\,{}^{1}_{0}\mathrm{n}\)"))

q(4, "Experimental Skills",
  p(r"In an experiment to measure focal length (f) of convex lens, the least counts of the measuring scales for the position of object (u) and for the position of image (v) are \(\Delta u\) and \(\Delta v\), respectively. The error in the measurement of the focal length of the convex lens will be :"),
  opts(r"\(\frac{\Delta u}{u} + \frac{\Delta v}{v}\)", r"\(f^2\left[\frac{\Delta u}{u^2} + \frac{\Delta v}{v^2}\right]\)",
       r"\(2f\left[\frac{\Delta u}{u} + \frac{\Delta v}{v}\right]\)", r"\(f\left[\frac{\Delta u}{u} + \frac{\Delta v}{v}\right]\)"),
  ["B"],
  p(r"\(f^{-1} = v^{-1} - u^{-1}\)",
    r"\(-f^{-2}\,df = -v^{-2}\,dv - u^{-2}\,du\)",
    r"\(\frac{df}{f^2} = \frac{dv}{v^2} + \frac{du}{u^2}\)",
    r"\(df = f^2\left[\frac{dv}{v^2} + \frac{du}{u^2}\right]\)"))

q(5, "Mechanical Properties of Fluids",
  p("Given below are two statements :",
    r"<b>Statement I</b> : When speed of liquid is zero everywhere, pressure difference at any two points depends on equation \(P_1 - P_2 = \rho g(h_2 - h_1)\)",
    r"<b>Statement II</b> : In ventury tube shown \(2gh = v_1^2 - v_2^2\)",
    img(5, 2, (435, 935, 820, 1215), "venturi tube with two vertical manometer tubes; the liquid level in the first (wider section, speed v1, pressure P1, area A1) stands a height h above the level in the second (narrow section, speed v2, pressure P2, area A2)"),
    "In the light of the above statements, choose the most appropriate answer from the options given below."),
  opts("Both Statement I and Statement II are correct.", "Statement I is incorrect but Statement II is correct.",
       "Both Statement I and Statement II are incorrect.", "Statement I is correct but Statement II is incorrect."),
  ["D"],
  p(img(5, 3, (185, 130, 600, 335), "venturi tube with two vertical manometer tubes; the liquid in the first tube (wide section, P1, A1, speed v1) stands a height h above the second (narrow section, P2, A2, speed v2)"),
    "Applying Bernoulli's equation",
    r"\(P_1 + \rho g h_1 + \frac{1}{2}\rho v_1^2 = P_2 + \rho g h_2 + \frac{1}{2}\rho v_2^2\)",
    r"[\(h_1\) and \(h_2\) are height of point from any reference level]",
    r"Given \(V_1 = V_2 = 0\) (for statement-I)",
    r"\(\therefore P_1 - P_2 = \rho g(h_1 - h_2)\)",
    "For statement-2",
    r"\(P_1 + \frac{1}{2}\rho v_1^2 = P_2 + \frac{1}{2}\rho v_2^2\)",
    r"\(P_1 - P_2 = \rho g h\)",
    r"\(P_1 - P_2 = \frac{1}{2}\rho v_2^2 - \frac{1}{2}\rho v_1^2\)",
    r"\(\rho g h = \frac{1}{2}\rho v_2^2 - \frac{1}{2}\rho v_1^2\)",
    r"\(2gh = v_2^2 - v_1^2\)",
    "Hence answer (4)"))

at(3)

q(6, "Thermal Properties of Matter",
  p(r"The resistances of the platinum wire of a platinum resistance thermometer at the ice point and steam point are 8 Ω and 10 Ω respectively. After inserting in a hot bath of temperature \(400^\circ\text{C}\), the resistance of platinum wire is :"),
  opts(r"\(2\,\Omega\)", r"\(16\,\Omega\)", r"\(8\,\Omega\)", r"\(10\,\Omega\)"),
  ["B"],
  p(r"Given \(R_0 = 8\,\Omega,\ R_{100} = 10\,\Omega\)",
    r"\(\therefore R_{100} = R_0(1 + \alpha\Delta T)\)",
    r"Also, \(R_{400} = R_0(1 + \alpha\Delta T')\)",
    r"\(\therefore 10 = 8(1 + \alpha \times 100) \Rightarrow 100\alpha = \frac{1}{4}\)",
    r"\(\therefore R_{400} = 8(1 + 400\alpha) = 8(1 + 1) = 16\,\Omega\)",
    "Hence option (2)"))

q(7, "Gravitation",
  p(r"A metal wire of uniform mass density having length L and mass M is bent to form a semicircular arc and a particle of mass m is placed at the centre of the arc. The gravitational force on the particle by the wire is:"),
  opts(r"\(\frac{GMm\pi}{2L^2}\)", r"\(0\)", r"\(\frac{GMm\pi^2}{L^2}\)", r"\(\frac{2GMm\pi}{L^2}\)"),
  ["D"],
  p(img(7, 3, (200, 1250, 460, 1395), "a semicircular arc of mass M and length L with radius R drawn from its centre O, where the particle is placed"),
    r"We have \(R = \frac{L}{\pi}\)",
    r"\(g_0 = \frac{2G\frac{M}{L}}{R} = \frac{2GM\pi}{L^2}\)",
    r"\(\therefore F_m = mg_0 = \frac{2GM\pi m}{L^2}\)",
    "Hence option (4)"))

at(4)

q(8, "Thermal Properties of Matter",
  p(r"On celcius scale the temperature of body increases by \(40^\circ\text{C}\). The increase in temperature on Fahrenheit scale is:"),
  opts(r"\(70^\circ\text{F}\)", r"\(68^\circ\text{F}\)", r"\(72^\circ\text{F}\)", r"\(75^\circ\text{F}\)"),
  ["C"],
  p(r"We know that per \(^\circ\text{C}\) change is equivalent to \(1.8^\circ\) change in \(^\circ\text{F}\).",
    r"\(\therefore 40^\circ\) change on celcius scale will corresponds to \(72^\circ\) change on Fahrenheit scale.",
    "Hence option (3)"))

q(9, "Ray Optics and Optical Instruments",
  p("An effective power of a combination of 5 identical convex lenses which are kept in contact along the principal axis is 25 D. Focal length of each of the convex lens is :"),
  opts("20 cm", "50 cm", "500 cm", "25 cm"),
  ["A"],
  p(r"We know that \(P_{eq} = \Sigma P_i\)",
    r"\(\therefore\) given all lenses are identical",
    r"\(\therefore 5P = 25\,\text{D}\)",
    r"\(\therefore P = 5\,\text{D}\)",
    r"\(\therefore \frac{1}{f} = 5 \Rightarrow f = \frac{1}{5}\,\text{m} = 20\,\text{cm}\)",
    "Hence option (1)"))

q(10, "Dual Nature of Radiation and Matter",
  p(r"Which figure shows the correct variation of applied potential difference (V) with photoelectric current (I) at two different intensities of light (\(I_1 \lt I_2\)) of same wavelengths :"),
  opts(img(10, 4, (190, 895, 430, 1065), "graph of photocurrent i against V: two curves starting at the same point on the V axis to the left of the origin, rising to saturation; the I2 curve saturates higher than the I1 curve"),
       img(10, 4, (700, 895, 950, 1066), "graph of photocurrent i against V: the I1 curve starts at -V0 and saturates; the I2 curve starts at a different point on the V axis, to the right of the origin, and rises past the I1 curve"),
       img(10, 4, (190, 1065, 430, 1240), "graph of photocurrent i against V: two curves start from the same point -V0 on the V axis; the I2 curve rises higher than the I1 curve"),
       img(10, 4, (700, 1065, 940, 1240), "graph of photocurrent i against V: the I2 curve starts at -V0 and the I1 curve starts at a stopping potential nearer the origin, so the two start at different points; the I2 curve is higher")),
  ["C"],
  p("Given lights are of same wavelength.",
    "Hence stopping potential will remain same.",
    r"Since \(I_2 \gt I_1\), hence saturation current corresponding to \(I_2\) will be greater than that corresponding to \(I_1\).",
    "Hence option (3)"))

at(5)

q(11, "Laws of Motion",
  p("A wooden block, initially at rest on the ground, is pushed by a force which increases linearly with time t. Which of the following curve best describes acceleration of the block with time :"),
  opts(img(11, 5, (185, 158, 425, 320), "graph of a against t: a horizontal straight line at constant a, starting on the a axis above the origin"),
       img(11, 5, (700, 155, 935, 320), "graph of a against t: a straight line rising from the origin (0,0)"),
       img(11, 5, (185, 335, 430, 500), "graph of a against t: a straight line rising from a point on the a axis above the origin (0,0)"),
       img(11, 5, (700, 335, 940, 500), "graph of a against t: a gently rising line from the origin that then curves steeply upward")),
  ["B"],
  p(img(11, 5, (185, 545, 495, 630), "a block of mass m on the ground pushed to the right by a force F"),
    r"\(F = ma \Rightarrow a = \frac{F}{m} = \frac{kt}{m}\)",
    "a vs t will be straight line passing through origin.",
    "Since option (2)."))

q(12, "Work, Energy and Power",
  p("If a rubber ball falls from a height h and rebounds upto the height of h/2. The percentage loss of total energy of the initial system as well as velocity ball before it strikes the ground, respectively, are :"),
  opts(r"\(50\%,\ \sqrt{\frac{gh}{2}}\)", r"\(50\%,\ \sqrt{gh}\)", r"\(40\%,\ \sqrt{2gh}\)", r"\(50\%,\ \sqrt{2gh}\)"),
  ["D"],
  p(r"Velocity just before collision \(= \sqrt{2gh}\)",
    r"Velocity just after collision \(= \sqrt{2g\left(\frac{h}{2}\right)}\)",
    r"\(\therefore \Delta KE = \frac{1}{2}m(2gh) - \frac{1}{2}mgh = \frac{1}{2}mgh\)",
    r"\(\therefore\) % loss in energy",
    r"\(= \frac{\Delta KE}{KE_1} \times 100 = \frac{\frac{1}{2}mgh}{\frac{1}{2}mg2h} \times 100 = 50\%\)",
    "Hence option (4)"))

q(13, "Waves",
  p(r"The equation of stationary wave is : \(y = 2a\sin\left(\frac{2\pi nt}{\lambda}\right)\cos\left(\frac{2\pi x}{\lambda}\right)\)",
    "Which of the following is NOT correct-"),
  opts(r"The dimensions of nt is [L]", r"The dimensions of n is \([LT^{-1}]\)", r"The dimensions of \(n/\lambda\) is [T]", r"The dimensions of x is [L]"),
  ["C"],
  p(r"Comparing the given equation with standard equation of standing \(\frac{2\pi n}{\lambda} = \omega\) and \(\frac{2\pi}{\lambda} = k\)",
    r"\(\left[\frac{n}{\lambda}\right] = [\omega] = T^{-1}\)",
    r"\([nt] = [\lambda] = L\)",
    r"\([n] = [\lambda\omega] = LT^{-1}\)",
    r"\([x] = [\lambda] = L\)",
    "Hence option (3)"))

at(6)

q(14, "Motion in a Straight Line",
  p(r"A body travels 102.5 m in n<sup>th</sup> second and 115.0 m in (n + 2)<sup>th</sup> second. The acceleration is :"),
  opts(r"9 m/s<sup>2</sup>", r"6.25 m/s<sup>2</sup>", r"12.5 m/s<sup>2</sup>", r"5 m/s<sup>2</sup>"),
  ["B"],
  p(r"Given, \(102.5 = u + \frac{a}{2}(2n - 1)\) and \(115 = u + \frac{a}{2}(2n + 3)\)",
    r"\(\Rightarrow 102.5 = u + an - \frac{a}{2}\) and \(115 = u + an + \frac{3a}{2}\)",
    r"\(12.5 = 2a \Rightarrow a = 6.25\ \text{m/s}^2\)",
    "Hence option (2)"))

q(15, "Current Electricity",
  p(r"To measure the internal resistance of a battery, potentiometer is used. For R = 10 Ω, the balance point is observed at \(\ell\) = 500 cm and for R = 1 Ω the balance point is observed at \(\ell\) = 400 cm. The internal resistance of the battery is approximately :"),
  opts(r"\(0.2\,\Omega\)", r"\(0.4\,\Omega\)", r"\(0.1\,\Omega\)", r"\(0.3\,\Omega\)"),
  ["D"],
  p(r"Let potential gradient be \(\lambda\).",
    r"\(\therefore i \times 10 = \lambda \times 500 = \varepsilon - ir_s\)",
    r"\(\Rightarrow 500\lambda = \varepsilon - 50\lambda r_s\)",
    "Also,",
    r"\(i' \times 1 = \lambda \times 400 = \varepsilon - i'r_s\)",
    r"\(\Rightarrow 400\lambda = \varepsilon - 400\lambda r_s\)",
    r"\(\therefore 100\lambda = 350\lambda r_s \Rightarrow r_s = \frac{10}{35} \approx 0.3\,\Omega\)"))

q(16, "Electric Charges and Fields",
  p(r"An infinitely long positively charged straight thread has a linear charge density \(\lambda\ \text{Cm}^{-1}\). An electron revolves along a circular path having axis along the length of the wire. The graph that correctly represents the variation of the kinetic energy of electron as a function of radius of circular path from the wire is :"),
  opts(img(16, 6, (185, 1045, 440, 1207), "graph of KE against r: a curve starting at the origin O and rising with increasing slope"),
       img(16, 6, (700, 1045, 935, 1210), "graph of KE against r: a horizontal straight line at constant KE"),
       img(16, 6, (185, 1215, 440, 1376), "graph of KE against r: a curve falling steeply from a high value and flattening towards the r axis"),
       img(16, 6, (700, 1205, 940, 1375), "graph of KE against r: a straight line rising from the origin O")),
  ["B"],
  p(img(16, 7, (185, 135, 470, 365), "an infinite line of positive charge density lambda drawn vertically; an electron (-e) moves on a dashed circular path of radius r around it"),
    r"Electric field E at a distance r due to infinite long wire is \(E = \frac{2k\lambda}{r}\)",
    r"For of electron \(\Rightarrow F = eE\)",
    r"\(F = e\left(\frac{2k\lambda}{r}\right)\)",
    r"\(F = \frac{2k\lambda e}{r}\)",
    "This force will provide required centrieptal force",
    r"\(F = \frac{mv^2}{r} = \frac{2k\lambda e}{r}\)",
    r"\(KE = \frac{1}{2}mv^2 = \frac{1}{2}m\left(\frac{2k\lambda e}{m}\right)\)",
    "This is constant so option (2) is correct."))

at(7)

q(17, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p("The value of net resistance of the network as shown in the given figure is :",
    img(17, 7, (430, 806, 800, 945), "three parallel branches between terminals at -6 V and -8 V: 15 Ω alone; 10 Ω in series with a diode conducting towards the -8 V terminal; 5 Ω in series with a diode pointing the opposite way")),
  opts(r"\(\left(\frac{5}{2}\right)\Omega\)", r"\(\left(\frac{15}{4}\right)\Omega\)", r"\(6\,\Omega\)", r"\(\left(\frac{30}{11}\right)\Omega\)"),
  ["C"],
  p(img(17, 7, (185, 1065, 570, 1225), "the same circuit with the diodes labelled 1 (in the 10 Ω branch) and 2 (in the 5 Ω branch)"),
    "Diode 2 is in reverse bias",
    "So current will not flow in branch of 2<sup>nd</sup> diode, So we can assume it to be broken wire.",
    "Diode 1 is in forward bias",
    "So it will behave like conducting wire. So new circuit will be",
    img(17, 8, (185, 105, 475, 225), "the reduced circuit: a 15 Ω resistor in parallel with a 10 Ω resistor between the -6 V and -8 V terminals"),
    r"\(R_{eq} = \frac{15 \times 10}{15 + 10} = \frac{15 \times 10}{25} = 6\,\Omega\)",
    "Correct answer (3)"))

at(8)

q(18, "Kinetic Theory",
  p("P-T diagram of an ideal gas having three different densities \\(\\rho_1, \\rho_2, \\rho_3\\) (in three different cases) is shown in the figure. Which of the following is correct :",
    img(18, 8, (430, 385, 620, 525), "P against T graph with three straight lines from near the origin; the line labelled rho1 is the steepest, rho2 is in the middle and rho3 is the least steep")),
  opts(r"\(\rho_2 \lt \rho_3\)", r"\(\rho_1 \gt \rho_2\)", r"\(\rho_1 \lt \rho_2\)", r"\(\rho_1 = \rho_2 = \rho_3\)"),
  ["B"],
  p("For ideal gas",
    r"\(PV = nRT\)",
    r"\(PV = \frac{m}{M}RT\)",
    r"\(P = \left(\frac{m}{V}\right)\frac{RT}{M}\)",
    r"\(P = \frac{\rho RT}{M}\)",
    "(Where m is mass of gas and M is molecular mass of gas)",
    img(18, 8, (270, 860, 475, 1010), "P against T graph with the three lines labelled rho1, rho2, rho3; a vertical dashed line at one temperature meets them at pressures P1, P2, P3 marked on the P axis, with P1 highest"),
    r"for same temperature \(P_1 \gt P_2 \gt P_3\)",
    r"So \(\rho_1 \gt \rho_2 \gt \rho_3\)",
    "So correct answer is (2)"))

q(19, "Motion in a Plane",
  p(r"The co-ordinates of a particle moving in x-y plane are given by : \(x = 2 + 4t,\ y = 3t + 8t^2\).",
    "The motion of the particle is :"),
  opts("non-uniformly accelerated.", "uniformly accelerated having motion along a straight line.",
       "uniform motion along a straight line.", "uniformly accelerated having motion along a parabolic path."),
  ["D"],
  p(r"\(x = 2 + 4t\)",
    r"\(\frac{dx}{dt} = v_x = 4\)",
    r"\(\frac{dv_x}{dt} = a_x = 0\)",
    r"\(y = 3t + 8t^2\)",
    r"\(\frac{dy}{dt} = v_y = 3 + 16t\)",
    r"\(\frac{dv_y}{dt} = a_y = 16\)",
    "the motion will be uniformly accelerated motion.",
    "For path",
    r"\(x = 2 + 4t\)",
    r"\(\frac{(x - 2)}{4} = t\)",
    "Put this value of t is equation of y",
    r"\(y = 3\left(\frac{x - 2}{4}\right) + 8\left(\frac{x - 2}{4}\right)^2\)",
    "this is a quadratic equation so path will be parabola.",
    "Correct answer (4)."))

at(9)

q(20, "Alternating Current",
  p("In an ac circuit, the instantaneous current is zero, when the instantaneous voltage is maximum. In this case, the source may be connected to :",
    "A. pure inductor.",
    "B. pure capacitor.",
    "C. pure resistor.",
    "D. combination of an inductor and capacitor.",
    "Choose the correct answer from the options given below :"),
  opts("A, B and C only", "B, C and D only", "A and B only", "A, B and D only"),
  ["D"],
  p(r"This is possible when phase difference is \(\frac{\pi}{2}\) between current and voltage so correct answer will be (4)"))

q(21, "Electric Charges and Fields",
  p(r"An infinite plane sheet of charge having uniform surface charge density \(+\sigma_s\ \text{C/m}^2\) is placed on x-y plane. Another infinitely long line charge having uniform linear charge density \(+\lambda_e\ \text{C/m}\) is placed at z = 4m plane and parallel to y-axis. If the magnitude value \(|\sigma_s| = 2|\lambda_e|\) then at point (0, 0, 2), the ratio of magnitudes of electric field values due to sheet charge to that of line charge is \(\pi\sqrt{n} : 1\). The value of n is _________."),
  [],
  {"value": 16, "tolerance": 0},
  p(img(21, 9, (195, 1150, 450, 1405), "3D axes x, y, z: a shaded sheet of charge +sigma_s in the x-y plane, and a dashed vertical line charge lambda_e passing through z = 4 on the z axis; the point (0, 0, 2) lies on the z axis between the origin and the line"),
    r"\(\frac{E_s}{E_\ell} = \frac{\sigma}{2\epsilon_0} \times \frac{2\pi\epsilon_0 r}{\lambda}\)",
    r"\(= \frac{\pi \times \sigma r}{\lambda}\)",
    r"\(= \frac{\pi \times 2\lambda \times 2}{\lambda} = \frac{4\pi}{1}\)",
    r"\(\therefore n = 16\)"))

at(10)

q(22, "Atoms",
  p(r"A hydrogen atom changes its state from n = 3 to n = 2. Due to recoil, the percentage change in the wave length of emitted light is approximately \(1 \times 10^{-n}\). The value of n is__________. [Given Rhc = 13.6 eV, hc = 1242 eV nm, h = \(6.6 \times 10^{-34}\) J s, mass of hydrogen atom = \(1.6 \times 10^{-27}\) kg]"),
  [],
  {"value": 7, "tolerance": 0},
  p(r"\(\Delta E = 13.6\left(\frac{1}{2^2} - \frac{1}{3^2}\right) = 1.9\ \text{eV}\)",
    r"\(\Delta E = \frac{hc}{\lambda}\)",
    r"\(\lambda = \frac{hc}{\Delta E}\)",
    r"\(P_i = P_f\)",
    r"\(0 = -mv + \frac{h}{\lambda'} \Rightarrow v = \frac{h}{m\lambda'}\)",
    r"\(\Delta E = \frac{1}{2}mv^2 + \frac{hc}{\lambda'}\)",
    r"\(= \frac{1}{2}m\left(\frac{h}{m\lambda'}\right)^2 + \frac{hc}{\lambda'}\)",
    "Now",
    r"\(\Delta E = \frac{h^2}{2m\lambda'^2} + \frac{hc}{\lambda'}\)",
    r"\(\lambda'^2\,\Delta E - hc\lambda' - \frac{h^2}{2m} = 0\)",
    r"\(\lambda' = \frac{hc \pm \sqrt{h^2c^2 + \frac{4\Delta E h^2}{2m}}}{2\Delta E}\)",
    r"\(\lambda' = \frac{hc \pm hc\sqrt{1 + \frac{2\Delta E}{mc^2}}}{2\Delta E}\)",
    r"\(\frac{\lambda'}{\lambda} = \frac{1 + \left(1 + \frac{2\Delta E}{mc^2}\right)^{1/2}}{2} = \frac{1 + 1 + \frac{\Delta E}{mc^2}}{2}\)",
    r"\(\frac{\lambda'}{\lambda} = 1 + \frac{\Delta E}{mc^2}\)",
    r"\(\frac{\lambda' - \lambda}{\lambda} = \frac{\Delta E}{2mc^2} = \frac{1.9 \times 1.6 \times 10^{-19}}{2 \times 1.67 \times 10^{-27} \times 9 \times 10^{16}} = 10^{-9}\)",
    r"\(\therefore\) % change \(\approx 10^{-7}\)",
    "Correct answer 7."))

at(11)

q(23, "Moving Charges and Magnetism",
  p(r"The magnetic field existing in a region is given by \(\vec{B} = 0.2(1 + 2x)\hat{k}\,\text{T}\). A square loop of edge 50 cm carrying 0.5A current is placed in x-y plane with its edge parallel to the x-y axes, as shown in figure. The magnitude of the net magnetic force experienced by the loop is ______ mN.",
    img(23, 11, (430, 195, 710, 385), "x-y axes with origin (0,0); dashed lines at x = 2 m and y = 2 m meet at a point which is the lower left corner of a small square current loop whose current flows anticlockwise")),
  [],
  {"value": 50, "tolerance": 0},
  p(r"Force on segment parallel to x-axis will cancel each other. Hence \(F_{net}\) will be due to portion parallel to y-axis.",
    r"\(F = 0.5 \times 0.5 \times 6 \times 0.2 - 0.5 \times 0.5 \times 0.2 \times 5\)",
    r"\(= 0.5 \times 0.5 \times 0.2\)",
    r"\(= 0.25 \times 0.2\)",
    r"\(= 50 \times 10^{-3}\ \text{N}\)",
    r"\(= 50\ \text{mN}\)"))

q(24, "Alternating Current",
  p(r"A alternating current at any instant is given by \(i = \left[6 + \sqrt{56}\sin\left(100\pi t + \frac{\pi}{3}\right)\right]\text{A}\). The rms value of the current is ________ A."),
  [],
  {"value": 8, "tolerance": 0},
  p(r"\(I_{rms} = \sqrt{\frac{\int i^2\,dt}{\int dt}}\)",
    r"\(I_{rms} = \sqrt{(6)^2 + \frac{(\sqrt{56})^2}{2}} = \sqrt{36 + 28} = \sqrt{64} = 8\ \text{A}\)"))

q(25, "Current Electricity",
  p(r"Twelve wires each having resistance 2Ω are joined to form a cube. A battery of 6 V emf is joined across point a and c. The voltage difference between e and f is_____ V.",
    img(25, 11, (430, 925, 610, 1128), "a cube whose twelve edges are 2 Ω wires, corners labelled a, b, c, d, e, f, g, h; a 6 V battery is connected between corners a and c")),
  [],
  {"value": 1, "tolerance": 0},
  p(img(25, 11, (195, 1175, 375, 1410), "the cube with the 6 V battery across a and c, showing the current i1 along a-b and a-e, i2 from a towards h, and i2/2 in each of the two branches at h"),
    r"For symmetry, current through e-b and g-d = 0",
    r"\(\therefore R_{eq} = \frac{4}{3} \times R = \frac{3}{2}\,\Omega\)",
    r"\(\therefore\) Current through battery \(= \frac{6 \times 2}{3} = 4\ \text{A}\)",
    r"\(i_2 = \frac{4}{8} \times 2 = 1\ \text{A}\)",
    r"\(\therefore \Delta V\) across e-f \(= \frac{i_2}{2} \times R = \frac{1}{2} \times 2 = 1\ \text{V}\)"))

at(12)

q(26, "Mechanical Properties of Fluids",
  p(r"A soap bubble is blown to a diameter of 7 cm. 36960 erg of work is done in blowing it further. If surface tension of soap solution is 40 dyne/cm then the new radius is ______ cm. Take \(\left(\pi = \frac{22}{7}\right)\)"),
  [],
  {"value": 7, "tolerance": 0},
  p(r"\(W = \Delta U = S\Delta A\)",
    r"\(36960\ \text{erg} = \frac{40\ \text{dyne}}{\text{cm}}\,8\pi\left[(r)^2 - \left(\frac{7}{2}\right)^2\right]\text{cm}^2\)",
    r"\(r = 7\ \text{cm}\)"))

q(27, "Wave Optics",
  p(r"Two wavelengths \(\lambda_1\) and \(\lambda_2\) are used in Young's double slit experiment \(\lambda_1\) = 450 nm and \(\lambda_2\) = 650 nm. The minimum order of fringe produced by \(\lambda_2\) which overlaps with the fringe produced by \(\lambda_1\) is n. The value of n is ____."),
  [],
  {"value": 9, "tolerance": 0},
  p(r"\(n_2\lambda_2 = n_1\lambda_1\)",
    r"\(\frac{n_2}{n_1} = \frac{\lambda_1}{\lambda_2}\)",
    r"\(= \frac{450}{650} = \frac{9}{13}\)",
    r"\(n_2 = 9\)"))

q(28, "Mechanical Properties of Solids",
  p(r"An elastic spring under tension of 3 N has a length a. Its length is b under tension 2 N. For its length (3a – 2b), the value of tension will be_____ N."),
  [],
  {"value": 5, "tolerance": 0},
  p(r"\(3 = K(a - \ell)\)",
    r"\(2 = K(b - \ell)\)",
    r"\(T = K(3a - 2b - \ell)\)",
    r"\(T = K(3(a - \ell) - 2(b - \ell))\)",
    r"\(= K\left[3\left(\frac{3}{K}\right) - 2\left(\frac{2}{K}\right)\right]\)",
    r"\(= 9 - 4\)",
    r"\(= 5\ \text{N}\)"))

at(13)

q(29, "Motion in a Plane",
  p(r"Two forces \(\vec{F}_1\) and \(\vec{F}_2\) are acting on a body. One force has magnitude thrice that of the other force and the resultant of the two forces is equal to the force of larger magntitude. The angle between \(\vec{F}_1\) and \(\vec{F}_2\) is \(\cos^{-1}\left(\frac{1}{n}\right)\). The value of |n| is ______."),
  [],
  {"value": 6, "tolerance": 0},
  p(r"\(|\vec{F}_1| = F\)",
    r"\(|\vec{F}_R| = |\vec{F}_2| = 3F\)",
    r"\(\vec{F}_R^2 = F_1^2 + F_2^2 + 2F_1F_2\cos\theta\)",
    r"\(9F^2 = F^2 + 9F^2 + 6F^2\cos\theta\)",
    r"\(\cos\theta = -\frac{1}{6}\)",
    r"\(\theta = \cos^{-1}\left(\frac{1}{-6}\right)\)",
    r"\(n = -6\)",
    r"\(|n| = 6\)"))

q(30, "System of Particles and Rotational Motion",
  p(r"A solid sphere and a hollow cylinder roll up without slipping on same inclined plane with same initial speed v. The sphere and the cylinder reaches upto maximum heights \(h_1\) and \(h_2\), respectively, above the initial level. The ratio \(h_1 : h_2\) is \(\frac{n}{10}\). The value of n is ______ ."),
  [],
  {"value": 7, "tolerance": 0},
  p(r"Gain in P.E. = Loss in K.E.",
    r"\(mgh = \frac{1}{2}mv^2\left(1 + \frac{K^2}{R^2}\right)\)",
    r"\(h \propto 1 + \frac{K^2}{R^2}\)",
    r"\(\frac{h_1}{h_2} = \frac{1 + \frac{2}{5}}{1 + 1} = \frac{7}{5 \times 2} = \frac{7}{10}\)",
    r"\(n = 7\)"))

paper.save()
