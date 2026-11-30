# JEE Advanced 2018 Paper 1 · Physics

18 questions, 0 flagged for review. ✅ marks the correct option. Source: `data/raw/jeeadv/2018/paper1/resonance_Physics.pdf`


---

## Q1 · Laws of Motion · OK · PDF page 3

The potential energy of a particle of mass m at a distance r from a fixed point O is given by $V(r) = kr^2/2$, where k is a positive constant of appropriate dimensions. This particle is moving in a circular orbit of radius R about the point O. If v is the speed of the particle and L is the magnitude of its angular momentum about O, which of the following statements is (are) true?

- **(A)** $v = \sqrt{\frac{k}{2m}}R$
- **(B)** $v = \sqrt{\frac{k}{m}}R$ ✅
- **(C)** $L = \sqrt{mk}R^2$ ✅
- **(D)** $L = \sqrt{\frac{mk}{2}}R^2$

**Answer:** B, C

**Solution:**

$U = \frac{kr^2}{2} \Rightarrow \vec{F} = -k\vec{r}$

$\frac{mv^2}{R} = kR \Rightarrow v = \sqrt{\frac{k}{m}}R$

Angular momentum $L = mvR = \sqrt{mk}\,R^2$


---

## Q2 · System of Particles and Rotational Motion · OK · PDF page 3

Consider a body of mass 1.0 kg at rest at the origin at time t = 0. A force $\vec{F} = (\alpha t\hat{i} + \beta\hat{j})$ is applied on the body, where $\alpha = 1.0\ \mathrm{Ns^{-1}}$ and $\beta = 1.0$ N. The torque acting on the body about the origin at time t = 1.0 s is $\vec{\tau}$. Which of the following statements is (are) true?

- **(A)** $|\vec{\tau}| = \frac{1}{3}$ Nm ✅
- **(B)** The torque $\vec{\tau}$ is in the direction of the unit vector $+\hat{k}$
- **(C)** The velocity of the body at t = 1 s is $\vec{v} = \frac{1}{2}(\hat{i} + 2\hat{j})$ ms<sup>&minus;1</sup> ✅
- **(D)** The magnitude of displacement of the body at t = 1 s is $\frac{1}{6}$ m

**Answer:** A, C

**Solution:**

m = 1 kg

$m\vec{a} = \vec{F} = t\hat{i} + \hat{j}$

$\vec{a} = t\hat{i} + \hat{j}$

$\frac{d\vec{v}}{dt} = t\hat{i} + \hat{j}$

$\vec{v} = \frac{t^2}{2}\hat{i} + t\hat{j} = \frac{1}{2}\hat{i} + \hat{j}$

$\vec{s} = \frac{t^3}{6}\hat{i} + \frac{t^2}{2}\hat{j}$

$\vec{s}(t=1) = \frac{1}{6}\hat{i} + \frac{1}{2}\hat{j}$

$\vec{\tau} = \vec{r} \times \vec{F} = \left[\frac{1}{6}\hat{i} + \frac{1}{2}\hat{j}\right] \times \left[\hat{i} + \hat{j}\right]$

$= \frac{1}{6}(\hat{i} \times \hat{j}) + \frac{1}{2}(\hat{j} \times \hat{i})$

$= \frac{1}{6}\hat{k} - \frac{1}{2}\hat{k} = \frac{-2}{6}\hat{k} = -\frac{1}{3}\hat{k}$

$|\vec{\tau}| = \frac{1}{3}$ at t = 1 sec


---

## Q3 · Mechanical Properties of Fluids · OK · PDF page 4

A uniform capillary tube of inner radius r is dipped vertically into a beaker filled with water. The water rises to a height h in the capillary tube above the water surface in the beaker. The surface tension of water is $\sigma$. The angle of contact between water and the wall of the capillary tube is $\theta$. Ignore the mass of water in the meniscus. Which of the following statements is (are) true?

- **(A)** For a given material of the capillary tube, h decreases with increase in r ✅
- **(B)** For a given material of the capillary tube, h is independent of $\sigma$
- **(C)** If this experiment is performed in a lift going up with a constant acceleration, then h decreases ✅
- **(D)** h is proportional to contact angle $\theta$

**Answer:** A, C

**Solution:**

$h = \frac{2\sigma\cos\theta}{\rho g r}$

When lift is going up with constant acceleration $h = \frac{2\sigma\cos\theta}{\rho(g + a)r}$


---

## Q4 · Electromagnetic Induction · OK · PDF page 5

In the figure below, the switches $S_1$ and $S_2$ are closed simultaneously at t = 0 and a current starts to flow in the circuit. Both the batteries have the same magnitude of the electromotive force (emf) and the polarities are as indicated in the figure. Ignore mutual inductance between the inductors. The current I in the middle wire reaches its maximum magnitude $I_{max}$ at time t = $\tau$. Which of the following statements is (are) true?

<img src="images/jeeadv-2018-p1-phy-q4/1.png" alt="a circuit with two loops: left loop with battery V, resistor R, inductor L and switch S1; right loop with battery V, resistor R, inductor 2L and switch S2; the two loops share the middle wire carrying the current I downward">

- **(A)** $I_{max} = \frac{V}{2R}$
- **(B)** $I_{max} = \frac{V}{4R}$ ✅
- **(C)** $\tau = \frac{L}{R}\ell n2$
- **(D)** $\tau = \frac{2L}{R}\ell n2$ ✅

**Answer:** B, D

**Solution:**

<img src="images/jeeadv-2018-p1-phy-q4/2.png" alt="the equivalent circuit with loop currents i1 in the left loop and i2 in the right loop, the middle wire carrying the difference">

$\Delta i$ (current in middle wire) $= i_1 - i_2$

$= \frac{V}{R}\left(1 - e^{-\frac{Rt}{L}}\right) - \frac{V}{R}\left(1 - e^{-\frac{Rt}{2L}}\right)$

$= \frac{V}{R}\left(e^{-\frac{Rt}{2L}} - e^{-\frac{Rt}{L}}\right)$

For $i_{max}$: $\frac{d}{dt}(\Delta i) = 0$

$\Rightarrow \frac{V}{R}\left(-\frac{R}{2L}e^{-\frac{Rt}{2L}} + \frac{R}{L}e^{-\frac{Rt}{L}}\right) = 0 \Rightarrow e^{-\frac{Rt}{L}} = \frac{1}{2}e^{-\frac{Rt}{2L}}$

$\Rightarrow e^{-\frac{Rt}{2L}} = \frac{1}{2}$ &amp; $t = \frac{2L}{R}\ell n2$

$\Rightarrow i_{max} = \frac{V}{4R}$


---

## Q5 · Moving Charges and Magnetism · OK · PDF page 6

Two infinitely long straight wires lie in the xy-plane along the lines x = $\pm$R. The wire located at x = +R carries a constant current $I_1$ and the wire located at x = &minus;R carries a constant current $I_2$. A circular loop of radius R is suspended with its centre at $(0, 0, \sqrt{3}R)$ and in a plane parallel to the xy-plane. This loop carries a constant current I in the clockwise direction as seen from above the loop. The current in the wire is taken to be positive if it is in the $+\hat{j}$ direction. Which of the following statements regarding the magnetic field $\vec{B}$ is (are) true?

- **(A)** If $I_1 = I_2$, then $\vec{B}$ <b>cannot</b> be equal to zero at the origin (0, 0, 0) ✅
- **(B)** If $I_1 \gt 0$ and $I_2 \lt 0$, then $\vec{B}$ can be equal to zero at the origin (0, 0, 0) ✅
- **(C)** If $I_1 \lt 0$ and $I_2 \gt 0$, then $\vec{B}$ can be equal to zero at the origin (0, 0, 0)
- **(D)** If $I_1 = I_2$, then the z-component of the magnetic field at the centre of the loop is $\left(-\frac{\mu_0 I}{2R}\right)$ ✅

**Answer:** A, B, D

> ⚠️ Resonance prints the answer only in its answer key and as the heading of the solution (A, B, D); no separate "Ans." line.

**Solution:**

Magnetic field due to ring at origin

$= \frac{\mu_0 \times I \times R^2}{2 \times 8R^3}(-\hat{K}) = \frac{\mu_0 I}{16R}(-\hat{K})$

Magnetic field at origin due to wires

$= \left(\frac{\mu_0 I_1}{2\pi R} - \frac{\mu_0 I_2}{2\pi R}\right)\hat{K}$

Here $I_1$ and $I_2$ will be substituted with sign

If $I_1 = I_2$ then $\vec{B}_0 = \frac{\mu_0 I}{16R}(-\hat{K})$

(B) It can be zero

If $I_1 \lt 0,\ I_2 \gt 0$ then $\vec{B}_0 = -\left[\frac{\mu_0(I_1 + I_2)}{2\pi R} + \frac{\mu_0 I}{16R}\right]\hat{K}$

(C) It can not be zero

(D)

<img src="images/jeeadv-2018-p1-phy-q5/1.png" alt="a circular loop with the field B1 and B2 of the two wires at its centre pointing in the plane, and the field B\_ring of the loop pointing straight down">

$B_1 = B_2$

magnetic field along z-axis is only due to ring

$B = \frac{\mu_0 I}{2R}$ in &minus;z direction


---

## Q6 · Thermodynamics · OK · PDF page 7

One mole of a monatomic ideal gas undergoes a cyclic process as shown in the figure (where V is the volume and T is the temperature). Which of the statements below is (are) true?

<img src="images/jeeadv-2018-p1-phy-q6/1.png" alt="a T versus V graph of a cycle: process I rises steeply at nearly constant V, process II is horizontal at the higher temperature to the right, process III curves down to the lower temperature, process IV is horizontal at the lower temperature back to the left">

- **(A)** Process I is an isochoric process
- **(B)** In process II, gas absorbs heat ✅
- **(C)** In process IV, gas releases heat ✅
- **(D)** Processes I and III are <b>not</b> isobaric ✅

**Answer:** B, C, D

**Solution:**

Process II is isothermal expansion

$\Rightarrow$ heat is positive

Process IV is isothermal compression

$\Rightarrow$ heat is negative


---

## Q7 · Motion in a Plane · OK · PDF page 7

Two vectors $\vec{A}$ and $\vec{B}$ are defined as $\vec{A} = \alpha\hat{i}$ and $\vec{B} = \alpha(\cos\omega t\,\hat{i} + \sin\omega t\,\hat{j})$, where $\alpha$ is a constant and $\omega = \pi/6$ rad s<sup>&minus;1</sup>. If $|\vec{A} + \vec{B}| = \sqrt{3}\,|\vec{A} - \vec{B}|$ at time t = $\tau$ for the first time, the value of $\tau$, in second, is \_\_\_\_\_\_\_\_\_\_.


**Answer:** 2 (± 0)

**Solution:**

$\vec{A} = a\hat{i}$ and $\vec{B} = a\cos\omega t\,\hat{i} + a\sin\omega t\,\hat{j}$

$|\vec{A} + \vec{B}| = \sqrt{3}\,|\vec{A} - \vec{B}|$

$\sqrt{(a + a\cos\omega t)^2 + (a\sin\omega t)^2} = \sqrt{3}\sqrt{(a - a\cos\omega t)^2 + (a\sin\omega t)^2}$

$\Rightarrow 2\cos\frac{\omega t}{2} = \pm\sqrt{3} \times 2\sin\frac{\omega t}{2}$

$\tan\frac{\omega t}{2} = \pm\frac{1}{\sqrt{3}}$

$\frac{\omega t}{2} = n\pi \pm \frac{\pi}{6}$

$\frac{\pi}{12}t = n\pi \pm \frac{\pi}{6}$

$t = (12n \pm 2)$ s

= 2 s, 10 s, 14 s ...................


---

## Q8 · Waves · OK · PDF page 8

Two men are walking along a horizontal straight line in the same direction. The man in front walks at a speed 1.0 ms<sup>&minus;1</sup> and the man behind walks at a speed 2.0 ms<sup>&minus;1</sup>. A third man is standing at a height 12 m above the same horizontal line such that all three men are in a vertical plane. The two walking men are blowing identical whistles which emit a sound of frequency 1430 Hz. The speed of sound in air is 330 ms<sup>&minus;1</sup>. At the instant, when the moving men are 10 m apart, the stationary man is equidistant from them. The frequency of beats in Hz, heard by the stationary man at this instant, is \_\_\_\_\_\_\_\_\_\_.


**Answer:** 5 (± 0)

**Solution:**

<img src="images/jeeadv-2018-p1-phy-q8/1.png" alt="the stationary man O at height 12 m above the line, with sources S1 (speed 2 m/s) and S2 (speed 1 m/s) 5 m on either side of the foot of the perpendicular, the lines of sight making angle theta with the horizontal">

$f_1 = f\left(\frac{v}{v - 2\cos\theta}\right)$, $f_2 = f\left(\frac{v}{v + \cos\theta}\right)$

Beat frequency $= f_1 - f_2$

$= \frac{fv \times 3\cos\theta}{(v - 2\cos\theta)(v + \cos\theta)} \approx \frac{2f\cos\theta}{v} = 5$


---

## Q9 · System of Particles and Rotational Motion · OK · PDF page 8

A ring and a disc are initially at rest, side by side, at the top of an inclined plane which makes an angle $60^\circ$ with the horizontal. They start to roll without slipping at the same instant of time along the shortest path. If the time difference between their reaching the ground is $(2 - \sqrt{3})/\sqrt{10}$ s, then the height of the top of the inclined plane, in metres, is \_\_\_\_\_\_\_\_\_\_. Take g = 10 ms<sup>&minus;2</sup>.


**Answer:** 0.75 (± 0.01)

**Solution:**

$a_{cm} = \frac{g\sin\theta}{1 + \frac{K^2}{R^2}} = \frac{\frac{\sqrt{3}g}{2}}{1 + \frac{K^2}{R^2}}$

$a_{ring} = \frac{\frac{\sqrt{3}g}{2}}{1 + 1} = \frac{\sqrt{3}g}{4}$

$a_{disc} = \frac{\frac{\sqrt{3}g}{2}}{1 + \frac{1}{2}} = \frac{g}{\sqrt{3}}$

$t_{ring} = \sqrt{\frac{2 \cdot \frac{2h}{\sqrt{3}}}{\frac{\sqrt{3}g}{4}}} = \sqrt{\frac{4h}{\sqrt{3}} \cdot \frac{4}{\sqrt{3}g}} = \sqrt{\frac{16h}{3g}}$

$t_{disc} = \sqrt{\frac{2 \cdot \frac{2h}{\sqrt{3}}}{\frac{g}{\sqrt{3}}}} = \sqrt{\frac{4h}{\sqrt{3}} \cdot \frac{\sqrt{3}}{g}} = \sqrt{\frac{4h}{g}}$

$\Delta t = \sqrt{\frac{16h}{3g}} - \sqrt{\frac{4h}{g}} = \sqrt{\frac{h}{g}}\left(\sqrt{\frac{16}{3}} - \sqrt{4}\right) = \sqrt{\frac{h}{g}}\left(\frac{4}{\sqrt{3}} - 2\right)$

$= 2\sqrt{\frac{h}{g}}\left(\frac{2 - \sqrt{3}}{\sqrt{3}}\right) = 2\sqrt{\frac{h}{3}} = 1$

$= \sqrt{\frac{h}{3}} = \frac{1}{2} \Rightarrow h = \frac{3}{4} = 0.75$ m


---

## Q10 · Oscillations · OK · PDF page 9

A spring-block system is resting on a frictionless floor as shown in the figure. The spring constant is 2.0 Nm<sup>&minus;1</sup> and the mass of the block is 2.0 kg. Ignore the mass of the spring. Initially the spring is in an unstretched condition. Another block of mass 1.0 kg moving with a speed of 2.0 ms<sup>&minus;1</sup> collides elastically with the first block. The collision is such that the 2.0 kg block does not hit the wall. The distance, in metres, between the two blocks when the spring returns to its unstretched position for the first time after the collision is \_\_\_\_\_\_\_\_\_\_.

<img src="images/jeeadv-2018-p1-phy-q10/1.png" alt="a 1 kg block moving right at 2 m/s towards a 2 kg block attached to a spring fixed to a wall on the right">


**Answer:** 2.09 (± 0.01)

**Solution:**

<img src="images/jeeadv-2018-p1-phy-q10/2.png" alt="the blocks just before the collision (1 kg moving right at 2 m/s) and just after it (1 kg moving left at V2, 2 kg moving right at V1)">

$V_1 + V_2 = 2$ .....(1)

$2V_1 - V_2 = 4$ .....(2)

$3V_1 = 4 \Rightarrow V_1 = \frac{4}{3}$, $V_2 = 2 - \frac{4}{3} = \frac{2}{3}$ m/s

$\Delta t = \frac{T}{2} = \frac{2\pi}{2}\sqrt{\frac{2}{2}} = \pi$ sec.

Distance $= \pi V_2 = \left(\frac{2}{3}\right)\left(\frac{22}{7}\right)$ m $= \frac{44}{21}$ m = 2.09


---

## Q11 · Electrostatic Potential and Capacitance · OK · PDF page 10

Three identical capacitors $C_1$, $C_2$ and $C_3$ have a capacitance of 1.0 $\mu$F each and they are uncharged initially. They are connected in a circuit as shown in the figure and $C_1$ is then filled completely with a dielectric material of relative permittivity $\varepsilon_r$. The cell electromotive force (emf) $V_0$ = 8V. First the switch $S_1$ is closed while the switch $S_2$ is kept open. When the capacitor $C_3$ is fully charged, $S_1$ is opened and $S_2$ is closed simultaneously. When all the capacitors reach equilibrium, the charge on $C_3$ is found to be 5 $\mu$C. The value of $\varepsilon_r$ = \_\_\_\_\_\_\_\_\_\_\_\_\_\_.

<img src="images/jeeadv-2018-p1-phy-q11/1.png" alt="a circuit with a battery V0 and switch S1 on the left, capacitors C1 (shaded, dielectric) and C2 in series with switch S2 in the middle branch, and C3 on the right">


**Answer:** 1.5 (± 0.01)

**Solution:**

<img src="images/jeeadv-2018-p1-phy-q11/2.png" alt="the circuit with S1 closed (C3 charged to V0 = 8 V) and the circuit after S1 is opened and S2 closed, with charges q, -q on C1 and C2 and CV0 - q, q on C3">

$\frac{CV_0 - q}{C} - \frac{q}{\varepsilon_r C} - \frac{q}{C} = 0$

$\frac{CV_0 - q}{C} = 5$

$5 = \frac{q}{C}\left(1 + \frac{1}{\varepsilon_r}\right)$

$8C - q = 5C$

$= 3\left(1 + \frac{1}{\varepsilon_r}\right)$

$\Rightarrow q = 3C$

$\frac{5}{3} = 1 + \frac{1}{\varepsilon_r} \Rightarrow \frac{1}{\varepsilon_r} = \frac{2}{3}$

$\varepsilon_r = \frac{3}{2} = 1.5$


---

## Q12 · Moving Charges and Magnetism · OK · PDF page 11

In the xy-plane, the region y &gt; 0 has a uniform magnetic field $B_1\hat{k}$ and the region y &lt; 0 has another uniform magnetic field $B_2\hat{k}$. A positively charged particle is projected from the origin along the positive y-axis with speed $v_0 = \pi$ ms<sup>&minus;1</sup> at t = 0, as shown in the figure. Neglect gravity in this problem. Let t = T be the time when the particle crosses the x-axis from below for the first time. If $B_2 = 4B_1$, the average speed of the particle, in ms<sup>&minus;1</sup>, along the x-axis in the time interval T is \_\_\_\_\_\_\_\_\_\_.

<img src="images/jeeadv-2018-p1-phy-q12/1.png" alt="the xy-plane with the region y > 0 holding field B1 and the region y < 0 holding field B2; a particle starts at the origin with speed v0 = pi m/s along the +y axis">


**Answer:** 2 (± 0)

**Solution:**

If average speed is considered along x-axis

$R_1 = \frac{mv_0}{qB_1}$, $R_2 = \frac{mv_0}{qB_2} = \frac{mv_0}{4qB_1}$

$R_1 \gt R_2$

distance along x-axis $\Delta x = 2(R_1 + R_2) = \frac{5mv_0}{2qB_1}$

Total time $= \frac{\pi m}{qB_1} + \frac{\pi m}{qB_2} = \frac{\pi m}{qB_1} + \frac{\pi m}{4qB_1} = \frac{5\pi m}{4qB_1}$

Magnitude of average speed $= \frac{\frac{5mv_0}{2qB_1}}{\frac{5\pi m}{4qB_1}} = 2$ m/s


---

## Q13 · Ray Optics and Optical Instruments · OK · PDF page 11

Sunlight of intensity 1.3 kWm<sup>&minus;2</sup> is incident normally on a thin convex lens of focal length 20 cm. Ignore the energy loss of light due to the lens and assume that the lens aperture size is much smaller than its focal length. The average intensity of light, in kWm<sup>&minus;2</sup>, at a distance 22 cm from the lens on the other side is \_\_\_\_\_\_\_\_\_\_.


**Answer:** 130 (± 0)

**Solution:**

<img src="images/jeeadv-2018-p1-phy-q13/1.png" alt="parallel rays of intensity I0 falling on a convex lens, converging to the focus 20 cm away and then diverging to a screen 2 cm beyond the focus">

$\frac{A_0'}{A_0} = \left(\frac{2}{20}\right)^2 = \frac{1}{100} \Rightarrow A_0' = \frac{A_0}{100}$

$\Rightarrow I_0' = \frac{I_0 A_0}{\frac{A_0}{100}} = 100 I_0 = 130$ kW/m<sup>2</sup>


---

## Q14 · Thermal Properties of Matter · OK · PDF page 12

Two conducting cylinders of equal length but different radii are connected in series between two heat baths kept at temperatures $T_1$ = 300K and $T_2$ = 100K, as shown in the figure. The radius of the bigger cylinder is twice that of the smaller one and the thermal conductivities of the materials of the smaller and the larger cylinders are $K_1$ and $K_2$ respectively. If the temperature at the junction of the two cylinders in the steady state is 200K, then $K_1/K_2$ = \_\_\_\_\_\_\_\_\_\_.

<img src="images/jeeadv-2018-p1-phy-q14/1.png" alt="two cylinders of equal length L joined in series between heat baths T1 (left) and T2 (right): the smaller cylinder of conductivity K1 and the bigger one of conductivity K2, surrounded by insulating material">


**Answer:** 4 (± 0)

**Solution:**

since rate of heat flow is same, we can say

$\frac{300 - 200}{R_1} = \frac{200 - 100}{R_2}$

$R_1 = R_2 \Rightarrow \frac{L_1}{K_1 A_1} = \frac{L_2}{K_2 A_2}$

$\Rightarrow \frac{K_1}{K_2} = \frac{A_2}{A_1} = 4$


---

## Q15 · Units and Measurement · OK · PDF page 12

<b>Paragraph \"X\"</b>

In electromagnetic theory, the electric and magnetic phenomena are related to each other. Therefore, the dimensions of electric and magnetic quantities must also be related to each other. In the questions below, [E] and [B] stand for dimensions of electric and magnetic fields respectively, while $[\varepsilon_0]$ and $[\mu_0]$ stand for dimensions of the permittivity and permeability of free space respectively. [L] and [T] are dimensions of length and time respectively. All the quantities are given in SI units.

The relation between [E] and [B] is

- **(A)** [E] = [B] [L] [T]
- **(B)** [E] = [B] [L]<sup>&minus;1</sup> [T]
- **(C)** [E] = [B] [L] [T]<sup>&minus;1</sup> ✅
- **(D)** [E] = [B] [L]<sup>&minus;1</sup> [T]<sup>&minus;1</sup>

**Answer:** C

**Solution:**

In terms of dimension

qE = qvB

E = vB

$[E] = [B]\,[LT^{-1}]$


---

## Q16 · Units and Measurement · OK · PDF page 13

<b>Paragraph \"X\"</b>

In electromagnetic theory, the electric and magnetic phenomena are related to each other. Therefore, the dimensions of electric and magnetic quantities must also be related to each other. In the questions below, [E] and [B] stand for dimensions of electric and magnetic fields respectively, while $[\varepsilon_0]$ and $[\mu_0]$ stand for dimensions of the permittivity and permeability of free space respectively. [L] and [T] are dimensions of length and time respectively. All the quantities are given in SI units.

The relation between $[\varepsilon_0]$ and $[\mu_0]$ is

- **(A)** $[\mu_0] = [\varepsilon_0][L]^2[T]^{-2}$
- **(B)** $[\mu_0] = [\varepsilon_0][L]^{-2}[T]^2$
- **(C)** $[\mu_0] = [\varepsilon_0]^{-1}[L]^2[T]^{-2}$
- **(D)** $[\mu_0] = [\varepsilon_0]^{-1}[L]^{-2}[T]^2$ ✅

**Answer:** D

> ⚠️ The printed working has a slip ("μ₀ = ε₀ . C²"); corrected to μ₀ = 1/(ε₀C²), which gives the printed result and answer.

**Solution:**

$C = \frac{1}{\sqrt{\mu_0 \varepsilon_0}}$

$C^2 = \frac{1}{\mu_0 \varepsilon_0}$

$\mu_0 = \varepsilon_0^{-1}\,C^{-2}$

$[\mu_0] = [\varepsilon_0]^{-1}\,L^{-2}T^2$


---

## Q17 · Units and Measurement · OK · PDF page 13

<b>Paragraph \"A\"</b>

If the measurement errors in all the independent quantities are known, then it is possible to determine the error in any dependent quantity. This is done by the use of series expansion and truncating the expansion at the first power of the error. For example, consider the relation z = x/y. If the errors in x, y and z are $\Delta x$, $\Delta y$ and $\Delta z$, respectively, then


$$
z \pm \Delta z = \frac{x + \Delta x}{y \pm \Delta y} = \frac{x}{y}\left(1 \pm \frac{\Delta x}{x}\right)\left(1 \pm \frac{\Delta y}{y}\right)^{-1}.
$$


The series expansion for $\left(1 \pm \frac{\Delta y}{y}\right)^{-1}$, to first power in $\Delta y/y$, is $1 \mp \left(\frac{\Delta y}{y}\right)$. The relative errors in independent variables are always added. So the error in z will be


$$
\Delta z = z\left(\frac{\Delta x}{x} + \frac{\Delta y}{y}\right).
$$


The above derivation makes the assumption that $\Delta x/x \ll 1$, $\Delta y/y \ll 1$. Therefore, the higher powers of these quantities are neglected.

Consider the ratio $r = \frac{(1 - a)}{(1 + a)}$ to be determined by measuring a dimensionless quantity a. If the error in the measurement of a is $\Delta a$ ($\Delta a/a \ll 1$), then what is the error $\Delta r$ in determining r?

- **(A)** $\frac{\Delta a}{(1 + a)^2}$
- **(B)** $\frac{2\Delta a}{(1 + a)^2}$ ✅
- **(C)** $\frac{2\Delta a}{(1 - a^2)}$
- **(D)** $\frac{2a\Delta a}{(1 - a^2)}$

**Answer:** B

**Solution:**

$\frac{dr}{da} = \frac{(1 + a)(-1) - (1 - a)}{(1 + a)^2}$

$\Rightarrow dr = \frac{-2\,da}{(1 + a)^2}$


---

## Q18 · Units and Measurement · OK · PDF page 14

<b>Paragraph \"A\"</b>

If the measurement errors in all the independent quantities are known, then it is possible to determine the error in any dependent quantity. This is done by the use of series expansion and truncating the expansion at the first power of the error. For example, consider the relation z = x/y. If the errors in x, y and z are $\Delta x$, $\Delta y$ and $\Delta z$, respectively, then


$$
z \pm \Delta z = \frac{x + \Delta x}{y \pm \Delta y} = \frac{x}{y}\left(1 \pm \frac{\Delta x}{x}\right)\left(1 \pm \frac{\Delta y}{y}\right)^{-1}.
$$


The series expansion for $\left(1 \pm \frac{\Delta y}{y}\right)^{-1}$, to first power in $\Delta y/y$, is $1 \mp \left(\frac{\Delta y}{y}\right)$. The relative errors in independent variables are always added. So the error in z will be


$$
\Delta z = z\left(\frac{\Delta x}{x} + \frac{\Delta y}{y}\right).
$$


The above derivation makes the assumption that $\Delta x/x \ll 1$, $\Delta y/y \ll 1$. Therefore, the higher powers of these quantities are neglected.

In an experiment the initial number of radioactive nuclei is 3000. It is found that $1000 \pm 40$ nuclei decayed in the first 1.0 s. For $|x| \ll 1$, $\ell n(1 + x) = x$ up to first power in x. The error $\Delta\lambda$, in the determination of the decay constant $\lambda$, in s<sup>&minus;1</sup>, is

- **(A)** 0.04
- **(B)** 0.03
- **(C)** 0.02 ✅
- **(D)** 0.01

**Answer:** C

**Solution:**

$N = N_0 e^{-\lambda t}$

$\ell n N = \ell n N_0 - \lambda t$

differentiate w.r.t. $\lambda$

$\frac{1}{N}\frac{dN}{d\lambda} = 0 - t$

$d\lambda = \frac{dN}{Nt} = \frac{40}{2000 \times 1} = 0.02$
