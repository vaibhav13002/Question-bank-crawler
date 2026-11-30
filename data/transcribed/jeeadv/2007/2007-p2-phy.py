"""JEE Advanced 2007 Paper 2, Physics (Q1 - Q22 as printed), from the official archived paper (official answers printed under each question).

Skipped (matrix-match grid, no options): Q20, Q21, Q22.
"""
from transcribe.kit import Paper, opts, p
paper = Paper("2007-p2-phy")
q, img, at = paper.q, paper.img, paper.at

STMT = opts(r"STATEMENT-1 is True, STATEMENT-2 is True; STATEMENT-2 is a correct explanation for STATEMENT-1",
            r"STATEMENT-1 is True, STATEMENT-2 is True; STATEMENT-2 is NOT a correct explanation for STATEMENT-1",
            r"STATEMENT-1 is True, STATEMENT-2 is False",
            r"STATEMENT-1 is False, STATEMENT-2 is True")

PARA = ("The paragraph (and figure) that these questions refer to is missing from the archived paper; "
        "the question is kept as printed. Check it against the original paper.")

at(1)

q(1, "Experimental Skills",
  p("In the experiment to determine the speed of sound using a resonance column,"),
  opts("prongs of the tuning fork are kept in a vertical plane",
       "prongs of the tuning fork are kept in a horizontal plane",
       "in one of the two resonances observed, the length of the resonating air column is close to the wavelength of sound in air",
       "in one of the two resonances observed, the length of the resonating air column is close to half of the wavelength of sound in air"),
  ["A"], None)

q(2, "Experimental Skills",
  p(r"A student performs an experiment to determine the Young's modulus of a wire, exactly 2 m long, by Searle's method. In a particular reading, the student measures the extension in the length of the wire to be 0.8 mm with an uncertainty of \(\pm 0.05\) mm at a load of exactly 1.0 kg. The student also measures the diameter of the wire to be 0.4 mm with an uncertainty of \(\pm 0.01\) mm. Take \(g = 9.8\ \text{m/s}^2\) (exact). The Young's modulus obtained from the reading is"),
  opts(r"\((2.0 \pm 0.3) \times 10^{11}\ \text{N/m}^2\)", r"\((2.0 \pm 0.2) \times 10^{11}\ \text{N/m}^2\)",
       r"\((2.0 \pm 0.1) \times 10^{11}\ \text{N/m}^2\)", r"\((2.0 \pm 0.05) \times 10^{11}\ \text{N/m}^2\)"),
  ["A", "B"], None,
  note="The official key accepts either (A) or (B).")

q(3, "Laws of Motion",
  p(r"A particle moves in the X-Y plane under the influence of a force such that its linear momentum is \(\vec{p}(t) = A[\hat{i}\cos(kt) - \hat{j}\sin(kt)]\), where \(A\) and \(k\) are constants. The angle between the force and the momentum is"),
  opts(r"\(0^\circ\)", r"\(30^\circ\)", r"\(45^\circ\)", r"\(90^\circ\)"),
  ["D"], None)

at(2)

q(4, "System of Particles and Rotational Motion",
  p(r"A small object of uniform density rolls up a curved surface with an initial velocity \(v\). It reaches up to a maximum height of \(\frac{3v^2}{4g}\) with respect to the initial position. The object is",
    img(4, 2, (340, 195, 690, 350), "a ball with velocity v at the bottom of a curved surface that rises to the right, with a dashed horizontal line at the start and a dashed vertical line at the top")),
  opts("ring", "solid sphere", "hollow sphere", "disc"),
  ["D"], None)

q(5, "Mechanical Properties of Fluids",
  p(r"Water is filled up to a height \(h\) in a beaker of radius \(R\) as shown in the figure. The density of water is \(\rho\), the surface tension of water is \(T\) and the atmospheric pressure is \(P_0\). Consider a vertical section ABCD of the water column through a diameter of the beaker. The force on water on one side of this section by water on the other side of this section has magnitude",
    img(5, 2, (800, 575, 1040, 850), "a cylindrical beaker of diameter 2R filled with water to height h, with the vertical section ABCD through a diameter")),
  opts(r"\(|2P_0 Rh + \pi R^2 \rho g h - 2RT|\)", r"\(|2P_0 Rh + R\rho g h^2 - 2RT|\)",
       r"\(|P_0 \pi R^2 + R\rho g h^2 - 2RT|\)", r"\(|P_0 \pi R^2 + R\rho g h^2 + 2RT|\)"),
  ["B"], None)

at(3)

q(6, "Electric Charges and Fields",
  p("A spherical portion has been removed from a solid sphere having a charge distributed uniformly in its volume as shown in the figure. The electric field inside the emptied space is",
    img(6, 3, (415, 180, 555, 320), "a solid charged sphere with a smaller spherical cavity cut out near its lower part")),
  opts("zero everywhere", "non-zero and uniform", "non-uniform", "zero only at its center"),
  ["B"], None)

q(7, "Electrostatic Potential and Capacitance",
  p(r"Positive and negative point charges of equal magnitude are kept at \(\left(0, 0, \frac{a}{2}\right)\) and \(\left(0, 0, \frac{-a}{2}\right)\), respectively. The work done by the electric field when another positive point charge is moved from \((-a, 0, 0)\) to \((0, a, 0)\) is"),
  opts("positive", "negative", "zero", "depends on the path connecting the initial and final positions"),
  ["C"], None)

at(4)

q(8, "Moving Charges and Magnetism",
  p(r"A magnetic field \(\vec{B} = B_0\hat{j}\) exists in the region \(a \lt x \lt 2a\) and \(\vec{B} = -B_0\hat{j}\), in the region \(2a \lt x \lt 3a\), where \(B_0\) is a positive constant. A positive point charge moving with a velocity \(\vec{v} = v_0\hat{i}\), where \(v_0\) is a positive constant, enters the magnetic field at \(x = a\). The trajectory of the charge in this region can be like,",
    img(8, 4, (645, 80, 990, 255), "a graph of the magnetic field against x: B0 for a less than x less than 2a and minus B0 for 2a less than x less than 3a")),
  opts(img(8, 4, (150, 435, 530, 615), "option A: trajectory in the x-z plane starting at x = a, curving upward (positive z) and levelling off beyond 3a"),
       img(8, 4, (535, 435, 925, 615), "option B: trajectory in the x-z plane starting at x = a, curving downward (negative z) and continuing downward beyond 3a"),
       img(8, 4, (150, 650, 530, 825), "option C: trajectory in the x-z plane rising to a cusp at x = 2a and returning to the axis at 3a"),
       img(8, 4, (535, 650, 925, 825), "option D: trajectory in the x-z plane dipping below the axis to a cusp at x = 2a and returning to the axis at 3a")),
  ["A"], None)

q(9, "Dual Nature of Radiation and Matter",
  p(r"Electrons with de-Broglie wavelength \(\lambda\) fall on the target in an X-ray tube. The cut-off wavelength of the emitted X-rays is"),
  opts(r"\(\lambda_0 = \frac{2mc\lambda^2}{h}\)", r"\(\lambda_0 = \frac{2h}{mc}\)",
       r"\(\lambda_0 = \frac{2m^2c^2\lambda^3}{h^2}\)", r"\(\lambda_0 = \lambda\)"),
  ["A"], None)

at(5)

q(10, "System of Particles and Rotational Motion",
  p("STATEMENT-1", "If there is no external torque on a body about its center of mass, then the velocity of the center of mass remains constant.",
    "because", "STATEMENT-2", "The linear momentum of an isolated system remains constant."),
  STMT, ["D"], None)

q(11, "Laws of Motion",
  p("STATEMENT-1", "A cloth covers a table. Some dishes are kept on it. The cloth can be pulled out without dislodging the dishes from the table.",
    "because", "STATEMENT-2", "For every action there is an equal and opposite reaction."),
  STMT, ["B"], None)

at(6)

q(12, "Electromagnetic Induction",
  p("STATEMENT-1", "A vertical iron rod has a coil of wire wound over it at the bottom end. An alternating current flows in the coil. The rod goes through a conducting ring as shown in the figure. The ring can float at a certain height above the coil.",
    img(12, 6, (775, 115, 945, 340), "a vertical iron rod with a coil wound at its bottom end and a conducting ring around the rod above the coil"),
    "because", "STATEMENT-2", "In the above situation, a current is induced in the ring which interacts with the horizontal component of the magnetic field to produce an average force in the upward direction."),
  STMT, ["A"], None)

q(13, "Kinetic Theory",
  p("STATEMENT-1", "The total translational kinetic energy of all the molecules of a given mass of an ideal gas is 1.5 times the product of its pressure and its volume.",
    "because", "STATEMENT-2", "The molecules of a gas collide with each other and the velocities of the molecules change due to the collision."),
  STMT, ["B"], None)

at(7)

q(14, "Waves",
  p("The speed of sound of the whistle is"),
  opts("340 m/s for passengers in A and 310 m/s for passengers in B", "360 m/s for passengers in A and 310 m/s for passengers in B",
       "310 m/s for passengers in A and 360 m/s for passengers in B", "340 m/s for passengers in both the trains"),
  ["B"], None, status="NEEDS_REVIEW", note=PARA)

q(15, "Waves",
  p("The distribution of the sound intensity of the whistle as observed by the passengers in train A is best represented by"),
  opts(img(15, 7, (210, 450, 500, 575), "option A: intensity against frequency, a raised step between f1 and f2 with its edges at f1 and f2"),
       img(15, 7, (615, 450, 905, 575), "option B: intensity against frequency, a raised step shifted to the left, starting before f1 and ending before f2"),
       img(15, 7, (210, 590, 500, 715), "option C: intensity against frequency, a raised step shifted to the right, starting after f1 and ending after f2"),
       img(15, 7, (615, 590, 910, 715), "option D: intensity against frequency, a wider raised step extending from before f1 to beyond f2")),
  ["A"], None, status="NEEDS_REVIEW", note=PARA)

q(16, "Waves",
  p("The spread of frequency as observed by the passengers in train B is"),
  opts("310 Hz", "330 Hz", "350 Hz", "290 Hz"),
  ["A"], None, status="NEEDS_REVIEW", note=PARA)

q(17, "Ray Optics and Optical Instruments",
  p("Light travels as a"),
  opts("parallel beam in each medium", "convergent beam in each medium", "divergent beam in each medium",
       "divergent beam in one medium and convergent beam in the other medium"),
  ["A"], None, status="NEEDS_REVIEW", note=PARA)

at(8)

q(18, "Wave Optics",
  p(r"The phases of the light wave at \(c, d, e\) and \(f\) are \(\phi_c, \phi_d, \phi_e\) and \(\phi_f\) respectively. It is given that \(\phi_c \neq \phi_f\)."),
  opts(r"\(\phi_c\) cannot be equal to \(\phi_d\)", r"\(\phi_d\) can be equal to \(\phi_e\)",
       r"\((\phi_d - \phi_f)\) is equal to \((\phi_c - \phi_e)\)", r"\((\phi_d - \phi_c)\) is not equal to \((\phi_f - \phi_e)\)"),
  ["C"], None, status="NEEDS_REVIEW", note=PARA)

q(19, "Ray Optics and Optical Instruments",
  p("Speed of light is"),
  opts("the same in medium-1 and medium-2", "larger in medium-1 than in medium-2", "larger in medium-2 than in medium-1",
       r"different at \(b\) and \(d\)"),
  ["B"], None, status="NEEDS_REVIEW", note=PARA)

paper.save()
