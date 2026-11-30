"""JEE Advanced 2007 Paper 1, Physics (Q1 - Q22 as printed), from the official archived paper.

Skipped (matrix-match grid, no options): Q20, Q21, Q22.
The archived PDF omits the passages that Q14-Q19 depend on (the two discs for Q14-Q16, the cylinder and piston
for Q17-Q19), so those questions are flagged.
"""
from transcribe.kit import Paper, opts, p

paper = Paper("2007-p1-phy")
q, img, at = paper.q, paper.img, paper.at

at(1)

q(1, "Current Electricity",
  p(r"A resistance of \(2\ \Omega\) is connected across one gap of a metre-bridge (the length of the wire is 100 cm) and an unknown resistance, greater than \(2\ \Omega\), is connected across the other gap. When these resistances are interchanged, the balance point shifts by 20 cm. Neglecting any corrections, the unknown resistance is"),
  opts(r"\(3\ \Omega\)", r"\(4\ \Omega\)", r"\(5\ \Omega\)", r"\(6\ \Omega\)"),
  ["A"], None)

q(2, "Ray Optics and Optical Instruments",
  p(r"In an experiment to determine the focal length (\(f\)) of a concave mirror by the \(u\)-\(v\) method, a student places the object pin A on the principal axis at a distance \(x\) from the pole P. The student looks at the pin and its inverted image from a distance keeping his/her eye in line with PA. When the student shifts his/her eye towards left, the image appears to the right of the object pin. Then,"),
  opts(r"\(x \lt f\)", r"\(f \lt x \lt 2f\)", r"\(x = 2f\)", r"\(x \gt 2f\)"),
  ["B"], None)

q(3, "Laws of Motion",
  p(r"Two particles of mass \(m\) each are tied at the ends of a light string of length \(2a\). The whole system is kept on a frictionless horizontal surface with the string held tight so that each mass is at a distance ‘\(a\)’ from the center P (as shown in the figure). Now, the mid-point of the string is pulled vertically upwards with a small but constant force \(F\). As a result, the particles move towards each other on the surface. The magnitude of acceleration, when the separation between them becomes \(2x\), is",
    img(3, 1, (795, 890, 1035, 1085), "two masses m on a horizontal string, each at distance a from the mid-point P, with an upward force F applied at P")),
  opts(r"\(\frac{F}{2m}\frac{a}{\sqrt{a^2 - x^2}}\)", r"\(\frac{F}{2m}\frac{x}{\sqrt{a^2 - x^2}}\)", r"\(\frac{F}{2m}\frac{x}{a}\)", r"\(\frac{F}{2m}\frac{\sqrt{a^2 - x^2}}{x}\)"),
  ["B"], None)

at(2)

q(4, "Electrostatic Potential and Capacitance",
  p("A long, hollow conducting cylinder is kept coaxially inside another long, hollow conducting cylinder of larger radius. Both the cylinders are initially electrically neutral."),
  opts("A potential difference appears between the two cylinders when a charge density is given to the inner cylinder",
       "A potential difference appears between the two cylinders when a charge density is given to the outer cylinder",
       "No potential difference appears between the two cylinders when a uniform line charge is kept along the axis of the cylinders",
       "No potential difference appears between the two cylinders when same charge density is given to both the cylinders"),
  ["A"], None)

q(5, "Electric Charges and Fields",
  p("Consider a neutral conducting sphere. A positive point charge is placed outside the sphere. The net charge on the sphere is then,"),
  opts("negative and distributed uniformly over the surface of the sphere",
       "negative and appears only at the point on the sphere closest to the point charge",
       "negative and distributed non-uniformly over the entire surface of the sphere",
       "zero"),
  ["D"], None)

q(6, "Electrostatic Potential and Capacitance",
  p(r"A circuit is connected as shown in the figure with the switch S open. When the switch is closed, the total amount of charge that flows from Y to X is",
    img(6, 2, (725, 935, 1035, 1165), "a 9 V battery connected across two parallel branches, one with a 3 microfarad capacitor in series with a 6 microfarad capacitor and the other with a 3 ohm resistor in series with a 6 ohm resistor; a switch S joins the junction X of the capacitors to the junction Y of the resistors")),
  opts("0", r"\(54\ \mu\)C", r"\(27\ \mu\)C", r"\(81\ \mu\)C"),
  ["C"], None)

at(3)

q(7, "Ray Optics and Optical Instruments",
  p(r"A ray of light traveling in water is incident on its surface open to air. The angle of incidence is \(\theta\), which is less than the critical angle. Then there will be"),
  opts("only a reflected ray and no refracted ray",
       "only a refracted ray and no reflected ray",
       r"a reflected ray and a refracted ray and the angle between them would be less than \(180^\circ - 2\theta\)",
       r"a reflected ray and a refracted ray and the angle between them would be greater than \(180^\circ - 2\theta\)"),
  ["C"], None)

q(8, "Nuclei",
  p(r"In the options given below, let \(E\) denote the rest mass energy of a nucleus and \(n\) a neutron. The correct option is"),
  opts(r"\(E\left({}^{236}_{92}\mathrm{U}\right) \gt E\left({}^{137}_{53}\mathrm{I}\right) + E\left({}^{97}_{39}\mathrm{Y}\right) + 2E(n)\)",
       r"\(E\left({}^{236}_{92}\mathrm{U}\right) \lt E\left({}^{137}_{53}\mathrm{I}\right) + E\left({}^{97}_{39}\mathrm{Y}\right) + 2E(n)\)",
       r"\(E\left({}^{236}_{92}\mathrm{U}\right) \lt E\left({}^{140}_{56}\mathrm{Ba}\right) + E\left({}^{94}_{36}\mathrm{Kr}\right) + 2E(n)\)",
       r"\(E\left({}^{236}_{92}\mathrm{U}\right) = E\left({}^{140}_{56}\mathrm{Ba}\right) + E\left({}^{94}_{36}\mathrm{Kr}\right) + 2E(n)\)"),
  ["A"], None)

q(9, "Atoms",
  p(r"The largest wavelength in the ultraviolet region of the hydrogen spectrum is 122 nm. The smallest wavelength in the infrared region of the hydrogen spectrum (to the nearest integer) is"),
  opts("802 nm", "823 nm", "1882 nm", "1648 nm"),
  ["B"], None)

at(4)

AR = ["Statement-1 is True, Statement-2 is True; Statement-2 is a correct explanation for Statement-1",
      "Statement-1 is True, Statement-2 is True; Statement-2 is NOT a correct explanation for Statement-1",
      "Statement-1 is True, Statement-2 is False",
      "Statement-1 is False, Statement-2 is True"]

q(10, "Work, Energy and Power",
  p("STATEMENT-1", "A block of mass \\(m\\) starts moving on a rough horizontal surface with a velocity \\(v\\). It stops due to friction between the block and the surface after moving through a certain distance. The surface is now tilted to an angle of \\(30^\\circ\\) with the horizontal and the same block is made to go up on the surface with the same initial velocity \\(v\\). The decrease in the mechanical energy in the second situation is smaller than that in the first situation.",
    "<b>because</b>", "STATEMENT-2", "The coefficient of friction between the block and the surface decreases with the increase in the angle of inclination."),
  opts(*AR), ["C"], None)

q(11, "Work, Energy and Power",
  p("STATEMENT-1", "In an elastic collision between two bodies, the relative speed of the bodies after collision is equal to the relative speed before the collision.",
    "<b>because</b>", "STATEMENT-2", "In an elastic collision, the linear momentum of the system is conserved."),
  opts(*AR), ["B", "D"], None,
  note="The official answer prints two alternatives: (B) OR (D); both are accepted.")

at(5)

q(12, "Ray Optics and Optical Instruments",
  p("STATEMENT-1", r"The formula connecting \(u\), \(v\) and \(f\) for a spherical mirror is valid only for mirrors whose sizes are very small compared to their radii of curvature.",
    "<b>because</b>", "STATEMENT-2", "Laws of reflection are strictly valid for plane surfaces, but not for large spherical surfaces."),
  opts(*AR), ["C"], None)

q(13, "Dual Nature of Radiation and Matter",
  p("STATEMENT-1", "If the accelerating potential in an X-ray tube is increased, the wavelengths of the characteristic X-rays do not change.",
    "<b>because</b>", "STATEMENT-2", "When an electron beam strikes the target in an X-ray tube, part of the kinetic energy is converted into X-ray energy."),
  opts(*AR), ["B"], None)

at(6)

MISS = "The archived paper omits the passage (and figure) this question refers to; check against the original paper before use."

q(14, "System of Particles and Rotational Motion",
  p(r"The ratio \(x_1/x_2\) is"),
  opts("2", r"\(\frac{1}{2}\)", r"\(\sqrt{2}\)", r"\(\frac{1}{\sqrt{2}}\)"),
  ["C"], None, status="NEEDS_REVIEW", note=MISS)

q(15, "System of Particles and Rotational Motion",
  p(r"When disc B is brought in contact with disc A, they acquire a common angular velocity in time \(t\). The average frictional torque on one disc by the other during this period is"),
  opts(r"\(\frac{2I\omega}{3t}\)", r"\(\frac{9I\omega}{2t}\)", r"\(\frac{9I\omega}{4t}\)", r"\(\frac{3I\omega}{2t}\)"),
  ["A"], None, status="NEEDS_REVIEW", note=MISS)

q(16, "System of Particles and Rotational Motion",
  p(r"The loss of kinetic energy during the above process is"),
  opts(r"\(\frac{I\omega^2}{2}\)", r"\(\frac{I\omega^2}{3}\)", r"\(\frac{I\omega^2}{4}\)", r"\(\frac{I\omega^2}{6}\)"),
  ["B"], None, status="NEEDS_REVIEW", note=MISS)

q(17, "Kinetic Theory",
  p(r"The piston is now pulled out slowly and held at a distance \(2L\) from the top. The pressure in the cylinder between its top and the piston will then be"),
  opts(r"\(P_0\)", r"\(\frac{P_0}{2}\)", r"\(\frac{P_0}{2} + \frac{Mg}{\pi R^2}\)", r"\(\frac{P_0}{2} - \frac{Mg}{\pi R^2}\)"),
  ["A"], None, status="NEEDS_REVIEW", note=MISS)

at(7)

q(18, "Kinetic Theory",
  p(r"While the piston is at a distance \(2L\) from the top, the hole at the top is sealed. The piston is then released, to a position where it can stay in equilibrium. In this condition, the distance of the piston from the top is"),
  opts(r"\(\left(\frac{2P_0\pi R^2}{\pi R^2 P_0 + Mg}\right)(2L)\)", r"\(\left(\frac{P_0\pi R^2 - Mg}{\pi R^2 P_0}\right)(2L)\)",
       r"\(\left(\frac{P_0\pi R^2 + Mg}{\pi R^2 P_0}\right)(2L)\)", r"\(\left(\frac{P_0\pi R^2}{\pi R^2 P_0 - Mg}\right)(2L)\)"),
  ["D"], None, status="NEEDS_REVIEW", note=MISS)

q(19, "Mechanical Properties of Fluids",
  p(r"The piston is taken completely out of the cylinder. The hole at the top is sealed. A water tank is brought below the cylinder and put in a position so that the water surface in the tank is at the same level as the top of the cylinder as shown in the figure. The density of the water is \(\rho\). In equilibrium, the height \(H\) of the water column in the cylinder satisfies",
    img(19, 7, (700, 510, 1035, 825), "an inverted cylinder of height L0 standing in a water tank, with its top level with the water surface and the water column of height H inside it")),
  opts(r"\(\rho g(L_0 - H)^2 + P_0(L_0 - H) + L_0P_0 = 0\)", r"\(\rho g(L_0 - H)^2 - P_0(L_0 - H) - L_0P_0 = 0\)",
       r"\(\rho g(L_0 - H)^2 + P_0(L_0 - H) - L_0P_0 = 0\)", r"\(\rho g(L_0 - H)^2 - P_0(L_0 - H) + L_0P_0 = 0\)"),
  ["C"], None, status="NEEDS_REVIEW", note=MISS)

paper.save()
