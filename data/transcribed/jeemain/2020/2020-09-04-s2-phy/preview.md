# 4 Sep 2020 Shift 2 · Physics

25 questions, 0 flagged for review. ✅ marks the correct option. Source: `data/raw/jeemain/2020/2020-09-04-s2/resonance_Physics-v1.pdf`


---

## Q1 · Gravitation · OK · PDF page 3

A body is moving in a low circular orbit about a planet of mass M and radius R. The radius of the orbit can be taken to be R itself. Then the ratio of the speed of this body in the orbit to the escape velocity from the planet is :

- **(A)** 1
- **(B)** $\frac{1}{\sqrt{2}}$ ✅
- **(C)** $\sqrt{2}$
- **(D)** 2

**Answer:** B

**Solution:**

$\frac{v_0}{v_e} = \frac{\sqrt{\frac{Gm}{r}}}{\sqrt{\frac{2Gm}{r}}} = \frac{1}{\sqrt{2}}$


---

## Q2 · Dual Nature of Radiation and Matter · OK · PDF page 3

In a photoelectric effect experiment, the graph of stopping potential V versus reciprocal of wavelength obtained is shown in the figure. As the intensity of incident radiation is increased :

<img src="images/jeemain-2020-09-04-s2-phy-q2/1.png" alt="graph of stopping potential Vs (vertical axis) against 1/lambda (horizontal axis): a straight line rising to the right from a point on the horizontal axis, making an angle theta with the axis">

- **(A)** Slope of the straight line get more steep
- **(B)** Graph does not change ✅
- **(C)** Straight line shifts to right
- **(D)** Straight line shifts to left

**Answer:** B

**Solution:**

$eV_S = h\nu - w$

$V_S = \frac{h\nu}{e} - \frac{w}{e}$

Frequency and work function are constant therefore graph does not change.


---

## Q3 · Laws of Motion · OK · PDF page 3

A small ball of mass m is thrown upward with velocity u from the ground. The ball experiences a resistive force $mkv^2$ where v is it speed. The maximum height attained by the ball is :

- **(A)** $\frac{1}{2k}\tan^{-1}\frac{ku^2}{g}$
- **(B)** $\frac{1}{k}\ln\left(1 + \frac{ku^2}{2g}\right)$
- **(C)** $\frac{1}{k}\tan^{-1}\frac{ku^2}{2g}$
- **(D)** $\frac{1}{2k}\ln\left(1 + \frac{ku^2}{g}\right)$ ✅

**Answer:** D

**Solution:**

$F_{net} = ma$

$-mg - mkv^2 = mv\frac{dv}{ds}$

$v\frac{dv}{ds} = -g - kv^2$

$-\int_{v_0}^{0}\frac{v\,dv}{g + kv^2} = \int_0^{h_{max}} ds = h_{max}$

$h_{max} = \frac{1}{2k}\ln\left(\frac{g + kv_0^2}{g}\right)$


---

## Q4 · Electrostatic Potential and Capacitance · OK · PDF page 4

A capacitor C is fully charged with voltage $V_0$. After disconnecting the voltage source, it is connected in parallel with another uncharged capacitor of capacitance C/2. The energy loss in the process after the charge is distributed between the two capacitors is :

- **(A)** $\frac{1}{6}CV_0^2$ ✅
- **(B)** $\frac{1}{2}CV_0^2$
- **(C)** $\frac{1}{4}CV_0^2$
- **(D)** $\frac{1}{3}CV_0^2$

**Answer:** A

> ⚠️ Energy loss = C1C2 V0^2 / (2(C1 + C2)) = (C x C/2) V0^2 / (3C) = CV0^2/6, option (1); NTA's option (3) does not follow. Resonance's answer and working are right.

**Solution:**

<img src="images/jeemain-2020-09-04-s2-phy-q4/1.png" alt="a charged capacitor C0 with its plus plate on the left and voltage V0, above an uncharged capacitor C0/2, joined in parallel as the arrow shows">

heat loss

$H = \frac{C_1C_2}{2(C_1 + C_2)}(V_1 - V_2)^2$

$= \frac{C \times \frac{C}{2}}{2\left(C + \frac{C}{2}\right)}(V_0 - 0)^2 = \frac{C}{6}V_0^2$

$H = \frac{1}{6}C_0V_0^2$


---

## Q5 · Semiconductor Electronics: Materials, Devices and Simple Circuits · OK · PDF page 5

Identify the operation performed by the circuit given below :

<img src="images/jeemain-2020-09-04-s2-phy-q5/1.png" alt="three NOR-type gates, one for each of the inputs A, B and C (each with its two inputs joined), whose outputs feed a three-input NOR gate that gives the final output">

- **(A)** NOT
- **(B)** AND ✅
- **(C)** NAND
- **(D)** OR

**Answer:** B

**Solution:**

<img src="images/jeemain-2020-09-04-s2-phy-q5/2.png" alt="a NOR gate with its two inputs joined together, which acts as a NOT gate">

Behaves like a not gate so boolean equation will be

$y = \overline{\bar{A} + \bar{B} + \bar{C}}$

$y = A \cdot B \cdot C$

whole arrangement behaves like a AND gate


---

## Q6 · Electromagnetic Waves · OK · PDF page 5

The electric field of a plane electromagnetic wave is given by $\vec{E} = E_0(\hat{x} + \hat{y})\sin(kz - \omega t)$. Its magnetic field will be given by

- **(A)** $\frac{E_0}{c}(\hat{x} + \hat{y})\sin(kz - \omega t)$
- **(B)** $\frac{E_0}{c}(\hat{x} - \hat{y})\sin(kz - \omega t)$
- **(C)** $\frac{E_0}{c}(\hat{x} - \hat{y})\cos(kz - \omega t)$
- **(D)** $\frac{E_0}{c}(-\hat{x} + \hat{y})\sin(kz - \omega t)$ ✅

**Answer:** D

**Solution:**

$\vec{E} \times \vec{B} \parallel \vec{C}$


---

## Q7 · Waves · OK · PDF page 5

The driver of bus approaching a big wall notices that the frequency of his bus's horn changes from 420 Hz to 490 Hz when he hears it after it gets reflected from the wall. Find the speed of the bus if speed of the sound is 330 ms<sup>&minus;1</sup> :

- **(A)** 81 kmh<sup>&minus;1</sup>
- **(B)** 71 kmh<sup>&minus;1</sup>
- **(C)** 61 kmh<sup>&minus;1</sup>
- **(D)** 91 kmh<sup>&minus;1</sup> ✅

**Answer:** D

**Solution:**

Frequency appeared at wall

$f_w = \frac{330}{330 - v}f$  ...(1)

$f' = \frac{330 + v}{330}f_w = \frac{330 + v}{330 - v}f$

$490 = \frac{330 + v}{330 - v}\times 420$

$v = \frac{330 \times 7}{91} \approx 25.38$ m/s = 91 km/h


---

## Q8 · Electromagnetic Induction · OK · PDF page 6

A series L-R circuit is connected to a battery of emf V. If the circuit is switched on at t = 0, then the time at which the energy stored in the inductor reaches (1/n) times of its maximum value, is :

- **(A)** $\frac{L}{R}\ln\left(\frac{\sqrt{n}}{\sqrt{n} - 1}\right)$ ✅
- **(B)** $\frac{L}{R}\ln\left(\frac{\sqrt{n} - 1}{\sqrt{n}}\right)$
- **(C)** $\frac{L}{R}\ln\left(\frac{\sqrt{n}}{\sqrt{n} + 1}\right)$
- **(D)** $\frac{L}{R}\ln\left(\frac{\sqrt{n} + 1}{\sqrt{n} - 1}\right)$

**Answer:** A

**Solution:**

<img src="images/jeemain-2020-09-04-s2-phy-q8/1.png" alt="a battery of emf E in series with a switch S, drawn as a short line">

Potential energy stored in inductor is given by $U = \frac{1}{2}LI^2$

$U \propto I^2$

$\frac{U}{U_0} = \left(\frac{I}{I_0}\right)^2$

$\frac{1}{n} = \left(\frac{I}{I_0}\right)^2$

$\frac{I}{I_0} = 1 - e^{-Rt/L} = \frac{1}{\sqrt{n}}$

$t = \frac{L}{R}\ln\frac{\sqrt{n}}{\sqrt{n} - 1}$


---

## Q9 · Work, Energy and Power · OK · PDF page 6

A person pushes a box on a rough horizontal plateform surface. He applies a force of 200 N over a distance of 15m. Thereafter, he gets progressively tired and his applied force reduces linearly with distance to 100 N. The total distance through which the box has been moved is 30 m. What is the work done by the person during the total movement of the box?

- **(A)** 5250 J ✅
- **(B)** 3280 J
- **(C)** 2780 J
- **(D)** 5690 J

**Answer:** A

**Solution:**

<img src="images/jeemain-2020-09-04-s2-phy-q9/1.png" alt="graph of force F against distance x: constant at 200 N from 0 to 15 m, then falling in a straight line to 100 N at 30 m, with a dashed line at 100 N">

$W = \text{area} = (200 \times 15) + \frac{1}{2}(100 + 200)\times 15$

$= 3000 + 2250$

$W = 5250$ J


---

## Q10 · Thermodynamics · OK · PDF page 7

Match the thermodynamics processes taking place in a system with the correct conditions. In the table : DQ is the heat supplied, DW is the work done and DU is change in internal energy of the system.

Match the following

(I) Adiabatic &nbsp;&nbsp; (A) $\Delta W = 0$

(II) Isothermal &nbsp;&nbsp; (B) $\Delta Q = 0$

(III) Isochoric &nbsp;&nbsp; (C) $\Delta U \neq 0,\ \Delta W \neq 0,\ \Delta Q \neq 0$

(IV) Isobaric &nbsp;&nbsp; (D) $\Delta U = 0$

- **(A)** I $\to$ A, II $\to$ A, III $\to$ B, IV $\to$ C
- **(B)** I $\to$ B, II $\to$ D, III $\to$ A, IV $\to$ C ✅
- **(C)** I $\to$ A, II $\to$ B, III $\to$ D, IV $\to$ D
- **(D)** I $\to$ B, II $\to$ A, III $\to$ D, IV $\to$ C

**Answer:** B

> ⚠️ The source printed (III) Isobaric and (IV) Isochoric, a swap: with those labels no option is right, and the key (2) needs III = Isochoric (W = 0) and IV = Isobaric (all of U, W, Q nonzero), so the two labels are restored to that order and the solution's 'In Isochoric W != 0' is corrected to W = 0. Option (4) prints 'IV -> Cs', read as 'IV -> C'.

**Solution:**

In Adiabatic $\Delta Q = 0$

In Isothermal $\Delta U = 0$

In Isochoric $\Delta W = 0$


---

## Q11 · System of Particles and Rotational Motion · OK · PDF page 7

Consider two uniform discs of the same thickness and different radii $R_1 = R$ and $R_2 = \alpha R$ made of the same material. If the ratio of their moments of inertia $I_1$ and $I_2$, respectively, about their axes is $I_1 : I_2 = 1 : 16$ then the value of $\alpha$ is :

- **(A)** 2 ✅
- **(B)** 4
- **(C)** $2\sqrt{2}$
- **(D)** $\sqrt{2}$

**Answer:** A

**Solution:**

Moment of inertia of disc is given by $I = \frac{MR^2}{2} = \frac{[\rho(\pi R^2)t]R^2}{2}$

$I \propto R^4$

$\frac{I_2}{I_1} = \left(\frac{R_2}{R_1}\right)^4$

$\frac{16}{1} = \alpha^4$

$\alpha = 2$


---

## Q12 · Units and Measurement · OK · PDF page 7

A quantity x is given by $(IFv^2/WL^4)$ in terms of moment of inertia I, force F, velocity v, work W and length L. The dimensional formula for x is same as that of :

- **(A)** force constant
- **(B)** energy density ✅
- **(C)** Planck's constant
- **(D)** coefficient of viscosity

**Answer:** B

> ⚠️ The printed working has the speed squared as $(L^1T^{-2})^2$ and an intermediate step $\frac{M^1L^{-2}T^{-2}}{L^3}$, which do not follow; written here with the correct $(L^1T^{-1})^2$ and the intermediate step left out. The result and the key are unaffected.

**Solution:**

$\frac{IFv^2}{WL^4} = \frac{(M^1L^2)(M^1L^1T^{-2})(L^1T^{-1})^2}{(M^1L^2T^{-2})(L^4)} = M^1L^{-1}T^{-2}$ = Energy density


---

## Q13 · Moving Charges and Magnetism · OK · PDF page 8

A circular coil has moment of inertia 0.8 kg m<sup>2</sup> around any diameter and is carrying current to produce a magnetic moment of 20 am<sup>2</sup>. The coil is kept initially in a vertical position and it can rotate freely around a horizontal diameter. When a uniform magnetic field of 4T is applied along the vertical, it starts rotating around its horizontal diameter. The angular speed the coil acquires after rotating by 60&deg; will be :

- **(A)** 20 rad s<sup>&minus;1</sup>
- **(B)** 10 rad s<sup>&minus;1</sup> ✅
- **(C)** $20\pi$ rad s<sup>&minus;1</sup>
- **(D)** $10\pi$ rad s<sup>&minus;1</sup>

**Answer:** B

**Solution:**

From energy conservation

$\frac{1}{2}I\omega^2 = U_{in} - U_f$

$= -MB\cos 60^\circ - (-MB)$

$\frac{MB}{2} = \frac{1}{2}I\omega^2$

$\frac{20 \times 4}{2} = \frac{1}{2}(0.8)\omega^2$

$100 = \omega^2$

$\omega = 10$ rad/s


---

## Q14 · Magnetism and Matter · OK · PDF page 8

A paramagnetic sample shows a net magnetisation of 6A/m when it is placed in an external magnetic field of 0.4 T at a temperature of 4K. When the sample is placed in an external magnetic field of 0.3T at a temperature of 24K, then the magnetisation will be :

- **(A)** 4 A/m
- **(B)** 0.75 A/m ✅
- **(C)** 2.25 A/m
- **(D)** 1 A/m

**Answer:** B

> ⚠️ The printed working ends with 'N = 0.25 A/m'; with $C = 60$ from the first case, $M = 60 \times 0.3 / 24 = 0.75$ A/m, which is option (2). Corrected to 0.75.

**Solution:**

$M = \frac{CB_{ext}}{T}$

Putting the value we get $M = 0.75$ A/m


---

## Q15 · Current Electricity · OK · PDF page 8

The value of current $i_1$ flowing from A to C in the circuit diagram is :

<img src="images/jeemain-2020-09-04-s2-phy-q15/1.png" alt="an 8 V battery across the points A and C of a bridge: A to B 2 ohm, B to C 2 ohm, A to D 2 ohm, D to C 2 ohm, B to D through two 5 ohm resistors in series, and A to C through two 4 ohm resistors in series, the current i1 flowing in the 4 ohm resistor from A">

- **(A)** 5A
- **(B)** 0.75 A
- **(C)** 2.25 A
- **(D)** 1 A ✅

**Answer:** D

> ⚠️ The printed key (2) and the 'A/m' units of options 2 to 4 are carried over from Q14 (whose answer is (2) 0.75 A/m). The bridge is balanced (2, 2, 2, 2 ohm), so B, D and the midpoint of the 4 ohm path are all at 4 V and the 5 ohm resistors carry no current; i1 = 8/(4 + 4) = 1 A, option (4), as the printed solution itself finds.

**Solution:**

<img src="images/jeemain-2020-09-04-s2-phy-q15/2.png" alt="the same bridge redrawn with the 8 V battery below: currents i1, i2 and i3 leaving the left node through the upper 2 ohm, the 4 ohm and the lower 2 ohm resistors">

$i_2 = \frac{8}{4 + 4} = 1$ Amp


---

## Q16 · Electric Charges and Fields · OK · PDF page 9

A particle of charge q and mass m is subjected to an electric field $E = E_0(1 - ax^2)$ in the x&ndash;direction, where a and $E_0$ are constants. Initially the particle was at rest at x = 0. Other than the initial position the kinetic energy of the particle becomes zero when the distance of the particle from the origin is :

- **(A)** a
- **(B)** $\sqrt{\frac{1}{a}}$
- **(C)** $\sqrt{\frac{3}{a}}$ ✅
- **(D)** $\sqrt{\frac{2}{a}}$

**Answer:** C

**Solution:**

$W_{ex} = \Delta K$, $K_f - K_i = 0$

$\int_0^x qE\,dx = 0$

$q\int_0^x E_0(1 - ax^2)\,dx = 0$

$qE_0\int_0^x (1 - ax^2)\,dx = 0$

$x - \frac{ax^3}{3} = 0$

$1 - \frac{ax^2}{3} = 0$

$\frac{ax^2}{3} = 1$

$x^2 = \frac{3}{a}$

$x = \sqrt{\frac{3}{a}}$


---

## Q17 · Mechanical Properties of Fluids · OK · PDF page 10

Two identical cylindrical vessels are kept on the ground and each contain the same liquid of density d. The area of the base of both vessels is S but the height of liquid in one vessel is $x_1$ and in the other, $x_2$. When both cylinders are connected through a pipe of negligible volume very close to the bottom, the liquid flows from one vessel to the other until it comes to equilibrium at a new height. The change in energy of the system in the process is :

- **(A)** $\frac{3}{4}gdS(x_2 - x_1)^2$
- **(B)** $\frac{1}{4}gdS(x_2 - x_1)^2$ ✅
- **(C)** $gdS(x_2 + x_1)^2$
- **(D)** $gdS(x_2^2 + x_1^2)$

**Answer:** B

**Solution:**

<img src="images/jeemain-2020-09-04-s2-phy-q17/1.png" alt="two identical vessels of base area S joined near the bottom by a pipe with a valve, filled with liquid of density rho to heights x1 on the left and x2 on the right">

Initial height of liquid in container's of same cross section are $x_1$ and $x_2$ respectively. Now value is opened find loss in potential energy when water level be become same

loss in PE $= U_i - U_f$

$= \left[\rho(A)x_1\frac{x_1}{2} + \rho Ax_2\frac{x_2}{2}\right]g - \left[\rho A\left(\frac{x_1 + x_2}{2}\right)\times\left(\frac{x_1 + x_2}{4}\right)\times 2\right]g$

$= \rho Ag\left[\frac{x_1^2}{2} + \frac{x_2^2}{2} - \frac{(x_1 + x_2)^2}{4}\right] = \frac{\rho Ag(x_1 - x_2)^2}{4}$


---

## Q18 · System of Particles and Rotational Motion · OK · PDF page 10

<img src="images/jeemain-2020-09-04-s2-phy-q18/1.png" alt="a rectangular sheet 60 cm wide and 80 cm high with x and y axes along its bottom and left edges, the centre of mass O inside it and the corner point O' at the top right">

For a uniform rectangular sheet shown in the figure, the ratio of moments of inertia about the axes perpendicular to the sheet and passing through O (the centre of mass) and O' (corner point) is:

- **(A)** 1/2
- **(B)** 1/4 ✅
- **(C)** 2/3
- **(D)** 1/8

**Answer:** B

**Solution:**

$\frac{I_O}{I_{O'}} = \frac{\frac{M}{12}(a^2 + b^2)}{\frac{M}{12}(a^2 + b^2) + M\left(\frac{a^2}{4} + \frac{b^2}{4}\right)} = \frac{\frac{M}{12}(a^2 + b^2)}{\frac{M}{3}(a^2 + b^2)} = \frac{1}{4}$


---

## Q19 · Mechanical Properties of Solids · OK · PDF page 11

A cube of metal is subjected to a hydrostatic pressure 4GPa. The percentage change in the length of the side of the cube is close to : (Given bulk modulus of metal, $B = 8 \times 10^{10}$ Pa)

- **(A)** 1.67 ✅
- **(B)** 5
- **(C)** 20
- **(D)** 0.6

**Answer:** A

**Solution:**

$\Delta P = (B)\frac{\Delta V}{V} = B \times 3\frac{\Delta L}{L}$

Putting the value of $\Delta P$ and B we get $\frac{\Delta L}{L}\times 100 = 1.67$


---

## Q20 · Nuclei · OK · PDF page 11

Find the Binding energy per nucleon for $^{120}_{50}\mathrm{Sn}$. Mass of proton $m_p = 1.00783$ U, mass of neutron $m_n = 1.00867$ U and mass of tin nucleus $m_{sn} = 119.902199$ U. (take 1U = 931 MeV)

- **(A)** 9.0 MeV
- **(B)** 8.5 MeV ✅
- **(C)** 8.0 MeV
- **(D)** 7.5 MeV

**Answer:** B

**Solution:**

Binding energy $= (\Delta M)C^2 = (\Delta M)\,931$

put the value of $\Delta M$

BE = 8.5 MeV


---

## Q21 · Current Electricity · OK · PDF page 11

Four resistance 40&Omega;, 60&Omega;, 90&Omega;, and 110&Omega; make the arms of a quadrilateral ABCD. Across AC is a battery of emf 40V and internal resistance negligible. The potential difference across BD in V is ......

<img src="images/jeemain-2020-09-04-s2-phy-q21/1.png" alt="a quadrilateral ABCD with 40 ohm between A and B, 60 ohm between B and C, 90 ohm between A and D and 110 ohm between D and C, and a 40 V battery connected across A and C">


**Answer:** 2 (± 0)

**Solution:**

<img src="images/jeemain-2020-09-04-s2-phy-q21/2.png" alt="the same quadrilateral ABCD with its four resistors and the 40 V battery across A and C">

From KVL

$V_B - 60\left(\frac{40}{100}\right) + 110\left(\frac{40}{200}\right) = V_D$

$V_B - V_D = 2$


---

## Q22 · Ray Optics and Optical Instruments · OK · PDF page 12

The distance between an object and a screen is 100 cm. A lens can produce real image of the object on the screen for two different positions between the screen and the object. The distance between these two positions is 40 cm. If the power of the lens is close to $\left(\frac{N}{100}\right)$D where N is an integer, the value of N is ..........


**Answer:** 476 (± 0)

> ⚠️ By the displacement method f = (100^2 - 40^2)/400 = 21 cm, so P = 100/21 D = 4.76 D = N/100 and the integer N is 476. NTA's 5 is the power in dioptres, not N.

**Solution:**

$f = \frac{D^2 - d^2}{4D} = \frac{100^2 - 40^2}{4(100)} = \frac{(100 + 40)(100 - 40)}{4(100)} = 21$ cm

$P = \frac{1}{f} = \frac{100}{21} = \frac{N}{100}$

$N = 476.19$


---

## Q23 · Kinetic Theory · OK · PDF page 12

The change in the magnitude of the volume of an ideal gas when a small additional pressure $\Delta P$ is applied at a constant temperature, is the same as the change when the temperature is reduced by a small quantity $\Delta T$ at constant pressure. The initial temperature and pressure of the gas were 300 K and 2 atm. respectively. If $|\Delta T| = C|\Delta P|$ then value of C in (K/atm) is ....


**Answer:** 150 (± 0)

**Solution:**

$PV = nRT$

$P\Delta V + V\Delta P = 0$

$\Delta V = -\frac{\Delta P}{P}V$  ...(i)

In second case

$P\Delta V = -nR\Delta T$

$\Delta V = -\frac{nR\Delta T}{P}$  ...(ii)

equating (i) and (ii)

$\frac{nR\Delta T}{P} = \frac{\Delta P}{P}V$

$\Delta T = \Delta P\,\frac{V}{nR}$

$C = \frac{V}{nR}$

Putting the value of V, n and R, C = 150


---

## Q24 · Motion in a Straight Line · OK · PDF page 13

The speed verses time graph for a particle is shown in the figure. The distance travelled (in m) by the particle during the time interval t = 0 to t = 5 s will be .....

<img src="images/jeemain-2020-09-04-s2-phy-q24/1.png" alt="graph of speed u in m/s (vertical axis, marks 2 to 10) against time in s (horizontal axis, marks 1 to 5): a straight line from the origin passing through the point (5 s, 8 m/s)">


**Answer:** 20 (± 0)

**Solution:**

<img src="images/jeemain-2020-09-04-s2-phy-q24/2.png" alt="speed v against time t: a straight line from the origin rising to 8 m/s at t = 5 s, with dashed lines to the axes">

Distance = Area of $|v| - t$ graph

$= \frac{1}{2}\times 8\times 5 = 20$ m


---

## Q25 · Wave Optics · OK · PDF page 13

Orange light of wavelength $6000 \times 10^{-10}$ m illuminates a single slit of width $0.6 \times 10^{-4}$ m. the maximum possible number of diffraction minima produced on both sides of the central maximum is :....


**Answer:** 198 (± 0)

> ⚠️ a/lambda = 100, and the n = 100 minimum would be at theta = 90 degrees, which cannot be formed, so n runs 1 to 99 on each side: 198 minima. The printed working gets n < 100 but then counts 100 per side for 200; its last line is corrected to 99 + 99 = 198.

**Solution:**

Light of wavelength $6000 \times 10^{-10}$ m passes through a single slit of width $0.6 \times 10^{-4}$ m. Find height of highest order of minima on both side central maxima

for minima

$d\sin\theta = n\lambda$

$\sin\theta = \frac{n\lambda}{d} \lt 1$

$n \le \frac{d}{\lambda}$

$n \lt \frac{0.6\times 10^{-4}}{6000\times 10^{-10}}$

$n \lt 100$

So n = 1, 2, ..., 99 on each side, and the total number of minima on both sides of the central maximum = 99 + 99 = 198
