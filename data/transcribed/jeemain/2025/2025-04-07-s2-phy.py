"""7 Apr 2025 Shift 2, Physics (Q26-Q50), from Resonance's questions-and-solutions PDF."""
from transcribe.kit import Paper, opts, p

paper = Paper("2025-04-07-s2-phy")
q, img, at = paper.q, paper.img, paper.at


at(2)

q(26, "Mechanical Properties of Fluids",
  p(r"A capillary tube of radius 0.1 mm is partly dipped in water (surface tension 70 dyn/cm and glass water contact angle \(\approx 0^\circ\)) with \(30^\circ\) inclined with the vertical. The length of water risen in the capillary is ______ cm. (Take g = 9.8 m/s<sup>2</sup>)"),
  opts(r"\(\frac{68}{5}\)", r"\(\frac{57}{2}\)", r"\(\frac{71}{5}\)", r"\(\frac{82}{5}\)"),
  ["D"],
  p(r"\(h = \frac{2T}{\rho g r}\cos\theta = \frac{2 \times (70 \times 10^{-3})}{(10^3)(9.8)(0.1 \times 10^{-3})}\cos\theta\)",
    r"\(h = \frac{1}{7}\) m",
    r"Length of water column = \(h \sec 30^\circ\)",
    img(26, 2, (195, 455, 430, 625), "capillary tube inclined at 30 degrees to the vertical in water; the length along the tube is h sec 30 degrees for a vertical rise h"),
    r"\(= \frac{1}{7} \times \frac{2}{\sqrt{3}} = \frac{200}{7\sqrt{3}}\) cm",
    r"\(= \frac{200\sqrt{3}}{21} = 16.5\) cm",
    r"The option (4) is \(\frac{82}{5} = 16.4\)",
    "So option (4) is correct."))

q(27, "Kinetic Theory",
  p("The helium and argon are put in the flask at the same room temperature (300 K). The ratio of average kinetic energies (per molecule) of helium and argon is :"),
  opts("10 : 1", r"1 : \(\sqrt{10}\)", "1 : 1", "1 : 10"),
  ["C"],
  p(r"The average KE of a gas molecule \(= \frac{f}{2}KT\). Since the degree of freedom and the temperature of He and Ar are same, so their average KE will be same.",
    "So option (3) is correct."))

q(28, "Electric Charges and Fields",
  p("Given below are two statements: one is labelled as Assertion (A) and the other is labelled as Reason (R).",
    "Assertion (A): The outer body of an air craft is made of metal which protects persons sitting inside from lightning-strikes.",
    "Reason (R): The electric field inside the cavity enclosed by a conductor is zero.",
    "In the light of the above statements, choose the most appropriate answer from the given below :"),
  opts("(A) is not correct and (R) is correct.",
       "Both (A) and (R) are correct but (R) is not the correct explanation of (A)",
       "Both (A) (R) are correct and (R) is the correct explanation of (A)",
       "(A) is correct but (R) is not correct"),
  ["C"],
  p("The conductor has a shielding effect. For a conductor, the external disturbances are cancelled out by the external induced charges, and its effect is not transmitted inside the cavity.",
    "Correct option will be (3)"))


at(3)

q(29, "Waves",
  p(r"The equation of a wave travelling on a string is \(y = \sin[20\pi x + 10\pi t]\), where x and t are distance and time in SI units. The minimum distance between two points having the same oscillating speed is :"),
  opts("10 cm", "20 cm", "5.0 cm", "2.5 cm"),
  ["C"],
  p(r"\(y = \sin(20\pi x + 10\pi t)\)",
    r"\(k = \frac{2\pi}{\lambda} = 20\pi \Rightarrow \lambda = 10\) cm",
    r"The minimum distance between the particles having same maximum speed \(= \frac{\lambda}{2} = \frac{10\ \mathrm{cm}}{2} = 5\) cm",
    img(29, 3, (170, 420, 445, 530), "sine wave with a point P at a zero crossing"),
    r"Actually the speed of the particles just before and just after the point 'P' will be same. So the minimum distance between two particle having same speed will be \(\rightarrow 0\)",
    "The language used in the question is not appropriate."),
  status="NEEDS_REVIEW",
  note="Resonance's answer is (3) 5.0 cm, but its own solution says the minimum distance between two points of equal speed tends to 0 and that the question's language is not appropriate. Answer in doubt.")

q(30, "Magnetism and Matter",
  p("Given below are two statements: one is labelled as <strong>Assertion (A)</strong> and the other is labelled as <strong>Reason (R).</strong>",
    "<strong>Assertion (A) :</strong> Magnetic monopoles do not exist.",
    "<strong>Reason (R) :</strong> Magnetic field lines are continuous and form closed loops.",
    "In the light of the above statements, choose the most appropriate answer from the options given below :"),
  opts("Both (A) and (R) are correct but (R) is not correct explanation of (A)",
       "(A) is correct but (R) is not correct",
       "(A) is not correct but (R) is correct",
       "Both (A) and (R) are correct and (R) is the correct explanation of (A)"),
  ["D"],
  p("If magnetic monopole had existed (Just like positive point charge), then the magnetic field lines would not form a closed loop. But since magnetic field lines always form a closed loop, so the magnetic monopoles do not exist.",
    img(30, 3, (170, 942, 775, 1068), "field lines spreading out from a positive point charge and from a hypothetical monopole N, against the closed field loops of a bar magnet"),
    "Correct answer will be (4)"))

q(31, "Electromagnetic Waves",
  p(r"The unit of \(\sqrt{\frac{2I}{\epsilon_0 c}}\) is :",
    "(I = intensity of an electromagnetic wave, c : speed of light)"),
  opts(r"NC<sup>-1</sup>", "Vm", "NC", "Nm"),
  ["A"],
  p(r"From ICU, \(\frac{I}{c} = \mu_d = \frac{1}{2}\epsilon_0 E^2\)",
    r"So \(\sqrt{\frac{2}{\epsilon_0}\left(\frac{I}{c}\right)} = \sqrt{\frac{2}{\epsilon_0}(\mu_d)} = \sqrt{\frac{2}{\epsilon_0}\left(\frac{1}{2}\epsilon_0 E^2\right)} = E \rightarrow \frac{\mathrm{Volt}}{\mathrm{Meter}}\)",
    "Answer will be (1)"))


at(4)

q(32, "Ray Optics and Optical Instruments",
  p(r"A transparent block A having refractive index \(\mu = 1.25\) is surrounded by another medium of refractive index \(\mu = 1.0\) as shown in figure. A light ray is incident on the flat face of the block with incident angle \(\theta\) as shown in figure. What is the maximum value of \(\theta\) for which light suffers total internal reflection at the top surface of the block?",
    img(32, 4, (430, 220, 750, 420), "block A of index 1.25 in a medium of index 1.0; a ray meets the vertical flat face at angle theta, refracts upward and meets the top surface at the critical angle")),
  opts(r"\(\tan^{-1}(3/4)\)", r"\(\tan^{-1}(4/3)\)", r"\(\sin^{-1}(3/4)\)", r"\(\cos^{-1}(3/4)\)"),
  ["C"],
  p(img(32, 4, (175, 530, 520, 750), "ray enters the vertical face at angle theta, refracts at angle r, and meets the top surface at angle 90 minus r from the normal"),
    r"(1) \(\sin\theta = (1.25)\sin r \Rightarrow \sin r = \frac{4\sin\theta}{5}\), \(\cos r = \sqrt{1 - \left(\frac{4\sin\theta}{5}\right)^2}\)",
    r"\(\cos r = \frac{\sqrt{25 - 16\sin^2\theta}}{5}\)",
    r"For TIR : \(90 - r > i_c\) where \(i_c = \sin^{-1}\left(\frac{1}{1.25}\right)\)",
    r"\(\sin(90 - r) > \frac{1}{1.25} \Rightarrow \cos r > \frac{4}{5} \Rightarrow \frac{\sqrt{25 - 16\sin^2\theta}}{5} > \frac{4}{5}\)",
    r"\(\Rightarrow 9 > 16\sin^2\theta \Rightarrow \sin\theta < \frac{3}{4} \Rightarrow \theta < \sin^{-1}\left(\frac{3}{4}\right)\)",
    "correct answer will be (3)"))

q(33, "Ray Optics and Optical Instruments",
  p(r"A mirror is used to produce an image with magnification of \(\frac{1}{4}\). If the distance between object and its image is 40 cm, then the focal length of the mirror is ______."),
  opts("15 cm", "12.7", "10 cm", "10.7 cm"),
  ["D"],
  p("The mirror may be either concave or convex.",
    "Lets assume that it is a concave mirror.",
    img(33, 5, (190, 180, 440, 330), "concave mirror with object at distance x and image at distance x/4 from the mirror, on the same side"),
    r"Distance between the object and image \(= \frac{3x}{4} = 40\)",
    r"So \(x = \frac{160}{3}\) so \(\frac{x}{4} = \frac{40}{3}\)",
    r"\(\frac{1}{v} + \frac{1}{u} = \frac{1}{f} \Rightarrow \frac{1}{-40/3} + \frac{1}{-160/3} = \frac{1}{f} \Rightarrow f = -\frac{32}{3} = -10.7\) cm",
    "Now let's assume that it is a convex mirror.",
    r"The distance between the object and image \(= \frac{5x}{4} = 40\)",
    img(33, 5, (240, 600, 670, 750), "convex mirror with object at distance x in front and image at distance x/4 behind the mirror"),
    r"\(x = 32\) so \(\frac{x}{4} = 8\)",
    r"\(\frac{1}{v} + \frac{1}{u} = \frac{1}{f} \Rightarrow \frac{1}{+8} + \frac{1}{-32} = \frac{1}{f} \Rightarrow f = +\frac{32}{3} = +10.7\) cm",
    "So the correct option will be (4)"))

at(5)

q(34, "Units and Measurement",
  p(r"The dimension of \(\sqrt{\frac{\mu_0}{\epsilon_0}}\) is equal to that of :",
    r"(\(\mu_0\) = Vacuum permeability and \(\epsilon_0\) = Vacuum permittivity)"),
  opts("Resistance", "capacitance", "Voltage", "Inductance"),
  ["A"],
  p(r"\(F = \frac{\mu_0 i^2}{2\pi r}\ell \Rightarrow [\mu_0] = \frac{F}{i^2}\) and \(\frac{1}{\sqrt{\mu_0\epsilon_0}} = C\)",
    r"\([\mu_0]\frac{1}{\sqrt{\mu_0\epsilon_0}} = \frac{Fc}{i^2} \Rightarrow \sqrt{\frac{\mu_0}{\epsilon_0}} = \frac{F \times \frac{L}{T}}{i \times \frac{q}{T}} = \frac{F \times L}{i \times q} = \frac{V}{i}\) = Resistance (R)",
    "Correct answer will be (1)"))

q(35, "Electric Charges and Fields",
  p(r"A dipole with two electric charges of 2 \(\mu\)C magnitude each, with separation distance 0.5 \(\mu\)m, is placed between the plates of a capacitor such that its axis is parallel to an electric field established between the plates which a potential difference of 5 V is applied. Separation between the plates is 0.5 mm. If the dipole is rotated by 30° from the axis, it tends to realign in the direction due to a torque. The value of the torque is:"),
  opts(r"\(5 \times 10^{-9}\) Nm", r"\(5 \times 10^{-3}\) Nm", r"\(2.5 \times 10^{-12}\) Nm", r"\(2.5 \times 10^{-9}\) Nm"),
  ["A"],
  p(img(35, 6, (165, 140, 530, 370), "dipole +q, -q between parallel plates, making 30 degrees with the field E"),
    r"\(E = \frac{\Delta V}{d} = \frac{5\ \mathrm{volt}}{0.5 \times 10^{-3}} = 10^4\) V/m",
    r"\(P = q\ell = (2 \times 10^{-6})(0.5 \times 10^{-6}) = 10^{-12}\) C m",
    r"\(\tau = PE\sin\theta = (10^{-12})(10^4)\sin 30^\circ = 5 \times 10^{-9}\) N.m",
    "Answer will be (1)"))


at(6)

q(36, "Dual Nature of Radiation and Matter",
  p(r"A photo emissive substance is illuminated with a radiation of wavelength \(\lambda_i\), so that is releases electrons with de-Broglie wavelength \(\lambda_e\). The longest wavelength of radiation that can emit photoelectron is \(\lambda_0\). Expression for de-Broglie wavelength is given by:"),
  opts(r"\(\lambda_e = \frac{h}{\sqrt{2mc\left(\frac{1}{\lambda_i} - \frac{1}{\lambda_0}\right)}}\)",
       r"\(\lambda_e = \sqrt{\frac{h\lambda_0}{2mc}}\)",
       r"\(\lambda_e = \sqrt{\frac{h}{2mc\left(\frac{1}{\lambda_i} - \frac{1}{\lambda_0}\right)}}\)",
       r"\(\lambda_e = \sqrt{\frac{h\lambda_i}{2mc}}\)"),
  ["C"],
  p("De-Broglie wavelength of an electron is :",
    r"\(\lambda_e = \frac{h}{P} \Rightarrow P = \frac{h}{\lambda_e} \Rightarrow KE = \frac{P^2}{2m} = \frac{h^2}{2m\lambda_e^2}\)",
    r"\(KE_{max} = \frac{hc}{\lambda_i} - \psi = hc\left(\frac{1}{\lambda_i} - \frac{\psi}{hc}\right)\) where \(\frac{\psi}{hc} = \frac{1}{\lambda_0}\)",
    r"\(KE_{max} = hc\left(\frac{1}{\lambda_i} - \frac{1}{\lambda_0}\right)\)",
    r"\(\frac{h^2}{2m\lambda_e^2} = hc\left(\frac{1}{\lambda_i} - \frac{1}{\lambda_0}\right)\)",
    r"\(\lambda_e = \sqrt{\frac{h}{2mc\left(\frac{1}{\lambda_i} - \frac{1}{\lambda_0}\right)}}\), Answer will be (3)"))


at(7)

q(37, "Thermodynamics",
  p(r"Match <strong>List -I</strong> with <strong>List-II</strong>.",
    "<strong>List -I</strong>",
    "A. Isothermal", "B. Adiabatic", "C. Isobaric", "D. Isochoric",
    "<strong>List-II</strong>",
    "I. ΔW (work done) = 0", "II. ΔQ(Supplied heat) = 0", "III. ΔU (Change in internal energy) ≠ 0", "IV. ΔU = 0",
    "Choose the correct answer from the options given below:"),
  opts("(A)-(IV), (B)-(II), (C)-(III), (D)-(I)",
       "(A)-(III), (B)-(II), (C)-(I), (D)-(IV)",
       "(A)-(IV), (B)-(I), (C)-(III), (D)-(II)",
       "(A)-(II), (B)-(IV), (C)-(I), (D)-(III)"),
  ["A"],
  p("(A) For isothermal process, temperature or internal energy remains constant, so ΔU = 0.",
    "(B) For adiabatic process, heat exchange zero, so ΔQ = 0",
    "(C) In an isobaric process, pressure remains constant, but the temperature may change, so ΔU need not be zero",
    "(D) In isochoric process, volume remains constant, so ΔW = 0",
    "So Answer will be (1)"))

q(38, "Ray Optics and Optical Instruments",
  p("Given below are two statements: one is labelled as Assertion (A) and the other is labelled as Reason (R).",
    "Assertion (A): Refractive index of glass is higher than that of air.",
    "Reason (R): Optical density of a medium is directly proportionate to its mass density which results in a proportionate refractive index.",
    "In the light of the above statements, choose the most appropriate answer from the options given below :"),
  opts("(A) is correct but (R) is not correct",
       "Both (A) and (R) are correct and (R) is the correct explanation of (A)",
       "Both (A) and (R) are correct but (R) is not the correct explanation of (A)",
       "(A) is not correct but (R) is correct"),
  ["A"],
  p("Refractive index of glass is actually greater than that of air.",
    "But the refractive index need not be proportional to mass density.",
    "Between water and turpentine, the mass density is greater for water, but refractive index is greater for turpentine.",
    "So, answer will be (1)"))

q(39, "Units and Measurement",
  p("Match <strong>List - I</strong> with <strong>List - II</strong>.",
    "<strong>List - I</strong>",
    "A. Mass density", "B. Impulse", "C. Power", "D. Moment of inertia",
    "<strong>List - II</strong>",
    r"I. \([ML^2T^{-3}]\)", r"II. \([MLT^{-1}]\)", r"III. \([ML^2T^0]\)", r"IV. \([ML^{-3}T^0]\)",
    "Choose the correct answer from the options given below :"),
  opts("(A)-(IV), (B)-(II), (C)-(III), (D)-(I)",
       "(A)-(I), (B)-(III), (C)-(IV), (D)-(II)",
       "(A)-(II), (B)-(III), (C)-(IV), (D)-(I)",
       "(A)-(IV), (B)-(II), (C)-(I), (D)-(III)"),
  ["D"],
  p(r"(A) \(\rho = \frac{\mathrm{mass}}{\mathrm{volume}} = \frac{M}{L^3} = M^1L^{-3}T^0\)",
    r"(B) Impulse \(= \Delta P = mv = (M)\left(\frac{L}{T}\right) = M^1L^1T^{-1}\)",
    r"(C) Power \(= \frac{dW}{dt} = \frac{M^1L^2T^{-2}}{T} = M^1L^2T^{-3}\)",
    r"(D) Moment of inertia \(I = mr^2 = (M)(L)^2 = M^1L^2T^0\)",
    "Answer will be (4)"))


at(8)

q(40, "Gravitation",
  p("Given below are two statements: one is labelled as <strong>Assertion (A)</strong> and the other is labelled as <strong>Reason (R).</strong>",
    "<strong>Assertion (A):</strong> The radius vector from the Sun to a planet sweeps out equal areas in equal intervals of time and thus areal velocity of planet is constant.",
    "<strong>Reason (R):</strong> For a central force field the angular momentum is a constant.",
    "In the light of the above statements, choose the most appropriate answer from the options given below:"),
  opts("Both (A) and (R) are correct and (R) is the correct explanation of (A)",
       "(A) is correct but (R) is not correct",
       "(A) is not correct but (R) is correct",
       "Both (A) and (R) are correct but (R) is not the correct explanation of (A)"),
  ["A"],
  p("Since the gravitational force is a central force, so the angular momentum of a planet about the sun remains conserved. Therefore the areal velocity of the planet about the sun also remains conserved."))

q(41, "Semiconductor Electronics: Materials, Devices and Simple Circuits",
  p("Consider the following logic circuit.",
    img(41, 8, (385, 545, 790, 685), "inputs A and B feed an AND gate; A and a NOT-gated B feed an OR gate; the outputs of the AND and OR gates feed a NAND gate with output Y"),
    "The output is Y = 0 when:"),
  opts("A = 0 and B = 1", "A = 1 and B = 0", "A = 1 and B = 1", "A = 0 and B = 0"),
  ["C"],
  p(img(41, 8, (165, 810, 690, 965), "the same circuit with the AND output marked A.B, the OR output marked A + B-bar, and the final output Y = (A.B)-bar"),
    r"\((A \cdot B) \cdot (A + \overline{B}) = A.B.A + A.B.\overline{B} = A.B\)",
    r"\(Y = \overline{A.B}\)",
    "So this system will act like a NAND gate.",
    r"If A = 1, B = 1 \(\Rightarrow A.B = 1 \Rightarrow y = \overline{A.B} = 0\)",
    "Answer will be (3)"))

q(42, "Motion in a Plane",
  p(r"A helicopter flying horizontally with a speed of 360 km/h at an altitude of 2 km, drops an object at an instant. The object hits the ground at a point O, 20 s after it is dropped. Displacement of 'O' from the position of helicopter where the object was released is: (use acceleration due to gravity g = 10 m/s<sup>2</sup> and neglect air resistance)"),
  opts("4 km", r"\(2\sqrt{5}\) km", "7.2 km", r"\(2\sqrt{2}\) km"),
  ["D"],
  p(img(42, 9, (160, 135, 640, 335), "helicopter at height 2000 m moving at 100 m/s drops an object that follows a parabola to the ground, range 2 km"),
    r"Range \(= u\sqrt{\frac{2H}{g}} = 100\sqrt{\frac{2 \times 2000}{10}} = 2000\) m = 2 km",
    r"|Displacement| \(= \sqrt{(2)^2 + (2)^2} = 2\sqrt{2}\) km, Answer will be (4)"))


at(9)

q(43, "Work, Energy and Power",
  p(r"An object with mass 500 g moves along x-axis with speed \(v = 4\sqrt{x}\) m/s. The force acting on the object is:"),
  opts("8 N", "6 N", "5 N", "4 N"),
  ["D"],
  p(r"\(v = 4\sqrt{x}\)",
    r"\(v^2 = 0^2 + 16x\)",
    r"\(v^2 = u^2 + 2ax\)",
    r"\(u = 0;\ 2a = 16 \Rightarrow a = 8\) m/sec<sup>2</sup> = constant",
    r"\(F_{net} = (m)(a) = (0.5)(8) = 4\) N",
    "Answer will be (4)"))

q(44, "Work, Energy and Power",
  p("Which one of the following forces cannot be expressed in terms of potential energy?"),
  opts("Frictional force", "Gravitational force", "Restoring force", "Coulomb's force"),
  ["A"],
  p("Since kinetic friction is a non-conservative force, so it cannot store energy in the form of potential energy. Answer will be (1)"))

q(45, "Nuclei",
  p("Given below are two statements: one is labelled as <strong>Assertion (A)</strong> and the other is labelled as <strong>Reason (R).</strong>",
    r"<strong>Assertion (A)</strong>: The density of the copper \(\left({}^{64}_{29}\mathrm{C}\right)\) nucleus is greater than that of the carbon \(\left({}^{12}_{6}\mathrm{C}\right)\) nucleus.",
    r"<strong>Reason (R):</strong> The nucleus of mass number A has a radius proportional to \(A^{1/3}\). In the light of the above statements, choose the most appropriate answer from the options given below :"),
  opts("(A) is not correct but (R) is correct",
       "(A) is correct but (R) is not correct",
       "Both (A) and (R) are correct and (R) is the correct explanation of (A)",
       "Both (A) and (R) are correct but (R) is not the correct explanation of (A)"),
  ["A"],
  p(r"Density of all the nuclei remains almost same \(\approx 2.3 \times 10^{17}\) kg/m<sup>3</sup>. The radius of a nucleus is \(r = r_0A^{1/3}\)",
    "correct answer will be (1)"))


q(46, "Electrostatic Potential and Capacitance",
  p(r"A parallel plate capacitor has charge \(5 \times 10^{-6}\) C. A dielectric slab is inserted between the plates and almost fills the space between the plates. If the induced charge on one face of the slab is \(4 \times 10^{-6}\) C then the dielectric constant of the slab is ______"),
  [],
  {"value": 5, "tolerance": 0},
  p(r"\(q_{induced} = xq\) where x = fractional polarization",
    r"\(4 \times 10^{-6} = (x)(5 \times 10^{-6}) \Rightarrow x = 0.8\)",
    r"Di-electric constant \(K = \frac{1}{1 - x} = \frac{1}{1 - 0.8} = \frac{1}{0.2} = 5\)"))

at(10)

q(47, "System of Particles and Rotational Motion",
  p(r"M and R be the mass and radius of a disc. A small disc of radius \(\frac{R}{3}\) is removed from the bigger disc as shown in figure. The moment of inertia of remaining part of bigger disc about an axis AB passing through the centre O and perpendicular to the plane of disc is \(\frac{4}{x}MR^2\). The value of x is ______.",
    img(47, 10, (475, 350, 715, 630), "disc of radius R with centre O and vertical axis AB; a small disc of radius R/3 with centre O' removed at the left edge on the horizontal diameter")),
  [],
  {"value": 9, "tolerance": 0},
  p(img(47, 10, (145, 670, 870, 882), "the remaining disc as the full disc (M, R) minus the small disc (M/9, R/3)"),
    r"\(I_1 = \frac{mR^2}{2}\)",
    r"\(I_2 = \frac{\left(\frac{m}{9}\right)\left(\frac{R}{3}\right)^2}{2} + \left(\frac{m}{9}\right)\left(\frac{2R}{3}\right)^2 = \frac{mR^2}{18}\)",
    r"\(I_{net} = I_1 - I_2 = \frac{mR^2}{2} - \frac{mR^2}{18} = \frac{4}{9}mR^2 = \frac{4}{x}mR^2\)",
    r"\(x = 9\)"))

q(48, "Thermal Properties of Matter",
  p(r"Two cylindrical rods A and B made of different materials, are joined in a straight line. The ratios of lengths, radii and thermal conductivities of these rods are: \(\frac{L_A}{L_B} = \frac{1}{2}\), \(\frac{r_A}{r_B} = 2\) and \(\frac{K_A}{K_B} = \frac{1}{2}\). The free ends of rods A and B are maintained at 400 K, 200 K, respectively. The temperature of rods interface is ______ K, when equilibrium is established."),
  [],
  {"value": 360, "tolerance": 0},
  p(img(48, 11, (150, 135, 770, 302), "rod A (L, 2r, K) at 400 K joined to rod B (2L, r, 2K) at 200 K"),
    r"\(R_1 = \frac{L}{(K)(4A)} = R,\quad R_2 = \frac{2L}{(2K)A} = \frac{L}{KA} = 4R\)",
    r"\(i_{in} = i_{out}\)",
    r"\(\frac{400 - T}{R} = \frac{T - 200}{4R} \Rightarrow T = 360\) K"))

at(11)

q(49, "Alternating Current",
  p(r"An inductor of reactance 100 \(\Omega\), a capacitor of reactance 50 \(\Omega\), and a resistor of resistance 50 \(\Omega\) are connected in series with an AC source of 10 V, 50 Hz. Average power dissipated by the circuit is ______ W.",
    img(49, 11, (400, 520, 775, 695), "resistor, inductor and capacitor in series with an AC source of 10 V rms")),
  [],
  {"value": 1, "tolerance": 0},
  p(r"\(|Z| = \sqrt{R^2 + (X_L - X_C)^2} = \sqrt{(50)^2 + (100 - 50)^2} = 50\sqrt{2}\ \Omega\)",
    r"\(i_{rms} = \frac{v_{rms}}{|Z|} = \frac{10}{50\sqrt{2}} = \frac{1}{5\sqrt{2}}\)",
    r"\(\langle\mathrm{Power}\rangle = i_{rms}^2 R = \left(\frac{1}{5\sqrt{2}}\right)^2 \times 50 = 1\) watt"))

q(50, "Electric Charges and Fields",
  p(r"The electric field in a region is given by \(\vec{E} = \left(2\hat{i} + 4\hat{j} + 6\hat{k}\right) \times 10^3\) N/C. The flux of the field through a rectangular surface parallel to x-z plane is 6.0 Nm<sup>2</sup>C<sup>-1</sup>. The area of the surface is ______ cm<sup>2</sup>."),
  [],
  {"value": 15, "tolerance": 0},
  p(r"\(\phi = \vec{E} \cdot \vec{S} = \left(2\hat{i} + 4\hat{j} + 6\hat{k}\right) \times 10^3 \cdot (A\,\hat{j})\)",
    r"\(6 = 4A \times 10^3 \Rightarrow A = 15 \times 10^{-4}\ \mathrm{m^2} = 15\ \mathrm{cm^2}\)"))

paper.save()
