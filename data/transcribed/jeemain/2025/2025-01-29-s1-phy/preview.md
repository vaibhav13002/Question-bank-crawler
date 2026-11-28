# 29 Jan 2025 Shift 1 · Physics

25 questions, 2 flagged for review. ✅ marks the correct option. Source: `data/raw/jeemain/2025/2025-01-29-s1/resonance_Physics.pdf`


---

## Q26 · Moving Charges and Magnetism · OK · PDF page 2

Consider a long straight wire of a circular cross-section (radius a) carrying a steady current i. The current is uniformly distributed across this cross-section. The distance from the centre of the wire's cross-section at which the magnetic field [inside the wire, outside the wire] is half of the maximum possible magnetic field, any where due to the wire, will be

- **(A)** $\left[\frac{a}{2}, 2a\right]$ ✅
- **(B)** $\left[\frac{a}{4}, 2a\right]$
- **(C)** $\left[\frac{a}{2}, 3a\right]$
- **(D)** $\left[\frac{a}{4}, \frac{3a}{2}\right]$

**Answer:** A

**Solution:**

$B_{in} = \frac{\mu_0 i}{2\pi R^2}(r) = \left(\frac{\mu_0 i}{2\pi R}\right)\left(\frac{1}{2}\right) \Rightarrow r = \frac{R}{2}$

$B_{out} = \frac{\mu_0 i}{2\pi r} = \left(\frac{\mu_0 i}{2\pi R}\right)\left(\frac{1}{2}\right) \Rightarrow r = 2R$

Answer will be (1)


---

## Q27 · Alternating Current · OK · PDF page 2

Given below are two statements : one is labelled as Assertion (A) and the other is labelled as Reason (R).

<strong>Assertion (A) :</strong> Choke coil is simply a coil having a large inductance but a small resistance. Choke coils are used with fluorescent mercury-tube fittings. If household electric power is directly connected to a mercury tube, the tube will be damaged.

<strong>Reason (R) :</strong> By using the choke coil, the voltage across the tube is reduced by a factor $\left(\frac{R}{\sqrt{R^2 + \omega^2 L^2}}\right)$, where $\omega$ is frequency of the supply across resistor R and inductor L. If the choke coil were not used, the voltage across the resistor would be the same as the applied voltage.

In the light of the above statements, choose the most appropriate answer from the options given below :

- **(A)** Both (A) and (R) are true and (R) is the correct explanation of (A) ✅
- **(B)** Both (A) and (R) are true but (R) is not the correct explanation of (A)
- **(C)** (A) is false but (R) is true
- **(D)** (A) is true but (R) is false

**Answer:** A

**Solution:**

<img src="images/jeemain-2025-01-29-s1-phy-q27/1.png" alt="choke coil L in series with tube-light R across an AC source v = v0 sin(wt)">

$i_0 = \frac{v_0}{\sqrt{R^2 + (L\omega)^2}}$

$V_{tube} = V_R = i_0 R = \frac{v_0}{\sqrt{R^2 + (L\omega)^2}} \times R$

If choke coil were not used, the voltage across tube light would be $v_0$, and due to the large voltage, the tube light would be damaged.

If a choke coil is used along with the tube-light, the voltage across the tube-light decreases by a factor of $\frac{R}{\sqrt{R^2 + (L\omega)^2}}$, so tube light will be safe.

Answer is (1)


---

## Q28 · Motion in a Plane · OK · PDF page 3

Two projectiles are fired with same initial speed from same point on ground at angles of $(45^\circ - \alpha)$ and $(45^\circ + \alpha)$, respectively, with the horizontal direction. The ratio of their maximum heights attained is :

- **(A)** $\frac{1 + \sin 2\alpha}{1 - \sin 2\alpha}$
- **(B)** $\frac{1 - \sin 2\alpha}{1 + \sin 2\alpha}$ ✅
- **(C)** $\frac{1 + \sin \alpha}{1 - \sin \alpha}$
- **(D)** $\frac{1 - \tan \alpha}{1 + \tan \alpha}$

**Answer:** B

**Solution:**

$H_1 = \frac{u^2 \sin^2(45^\circ - \alpha)}{2g}$, $H_2 = \frac{u^2 \sin^2(45^\circ + \alpha)}{2g}$

$\frac{H_1}{H_2} = \frac{\sin^2(45^\circ - \alpha)}{\sin^2(45^\circ + \alpha)} = \frac{1 - \cos(90^\circ - 2\alpha)}{1 - \cos(90^\circ + 2\alpha)} = \frac{1 - \sin 2\alpha}{1 + \sin 2\alpha}$

Ans. will be (2)


---

## Q29 · Semiconductor Electronics: Materials, Devices and Simple Circuits · OK · PDF page 3

<img src="images/jeemain-2025-01-29-s1-phy-q29/1.png" alt="inputs A and B feed a NAND gate and a NOR gate; their outputs feed a NAND gate giving Y">

For the circuit shown above, equivalent GATE is :

- **(A)** NAND gate
- **(B)** NOT gate
- **(C)** AND gate
- **(D)** OR gate ✅

**Answer:** D

**Solution:**

<img src="images/jeemain-2025-01-29-s1-phy-q29/2.png" alt="the same circuit annotated: NAND output = A-bar + B-bar, NOR output = A-bar.B-bar, final output = A + B">

$\overline{A \cdot B} = \bar{A} + \bar{B}$, $\overline{A + B} = \bar{A} \cdot \bar{B}$

$(\bar{A} \cdot \bar{B}) \cdot (\bar{A} + \bar{B}) = \bar{A} \cdot \bar{B} + \bar{A} \cdot \bar{B} = \bar{A} \cdot \bar{B}$

output $= \overline{\bar{A} \cdot \bar{B}} = \bar{\bar{A}} + \bar{\bar{B}} = A + B$ = OR gate

Ans. will be (4)


---

## Q30 · Thermodynamics · OK · PDF page 3

The work done in an adiabatic change in an ideal gas depends upon only :

- **(A)** change in its specific heat
- **(B)** change in its pressure
- **(C)** change in its temperature ✅
- **(D)** change in its volume

**Answer:** C

**Solution:**

$Q = W + \Delta U$, for adiabatic process $Q = 0$

$\Rightarrow W = -\Delta U$

$\Rightarrow W = -\left(n\left(\frac{f}{2}R\right)(T_f - T_i)\right) \propto$ change in temperature

Ans. will be (3)


---

## Q31 · Electric Charges and Fields · OK · PDF page 4

An electric dipole of mass m, charge q, and length $\ell$ is placed in a uniform electric field $\vec{E} = E_0\hat{i}$. When the dipole is rotated slightly from its equilibrium position and released, the time period of its oscillations will be :

- **(A)** $2\pi\sqrt{\frac{m\ell}{qE_0}}$
- **(B)** $2\pi\sqrt{\frac{m\ell}{2qE_0}}$ ✅
- **(C)** $\frac{1}{2\pi}\sqrt{\frac{2m\ell}{qE_0}}$
- **(D)** $\frac{1}{2\pi}\sqrt{\frac{m\ell}{2qE_0}}$

**Answer:** B

**Solution:**

<img src="images/jeemain-2025-01-29-s1-phy-q31/1.png" alt="dipole with masses m at each end inclined at angle theta to the uniform field E">

$\tau_{net} = PE\sin\theta$

$\tau_{net} = -(PE)\theta$

$\tau_{net} = k\theta$

$T = 2\pi\sqrt{\frac{I_{cm}}{PE}} = 2\pi\sqrt{\frac{m\left(\frac{\ell}{2}\right)^2 + m\left(\frac{\ell}{2}\right)^2}{(q\ell)E_0}} = 2\pi\sqrt{\frac{m\ell}{2qE_0}}$

Ans. will be (2)


---

## Q32 · Oscillations · OK · PDF page 4

Given below are two statements : one is labelled as <strong>Assertion (A)</strong> and the other is labelled as <strong>Reason (R)</strong>

<strong>Assertion (A) :</strong> Time period of a simple pendulum is longer at the top of a mountain than that at the base of the mountain.

<strong>Reason (R) :</strong> time period of a simple pendulum decreases with increasing value of acceleration due to gravity and vice-versa.

In the light of the above statement, choose the most appropriate answer from the options given below :

- **(A)** (A) is false but (R) is true
- **(B)** Both (A) and (R) are true and (R) is the correct explanation of (A) ✅
- **(C)** (A) is true but (R) is false
- **(D)** Both (A) and (R) are true but (R) is not the correct explanation of (A)

**Answer:** B

**Solution:**

$T = 2\pi\sqrt{\frac{\ell}{g}} \Rightarrow T \propto \sqrt{\frac{1}{g}}$

On mountains $g \downarrow$

$\Rightarrow T \uparrow$, Answer will be (2)


---

## Q33 · Ray Optics and Optical Instruments · OK · PDF page 5

Let u and v be the distance of the object and the image from a lens of focal length f. The correct graphical representation of u and v for a convex lens when $|u| \gt f$, is

- **(A)** <img src="images/jeemain-2025-01-29-s1-phy-q33/1.png" alt="graph 1: straight line rising from the dashed line u = f, v on vertical axis, u to the left">
- **(B)** <img src="images/jeemain-2025-01-29-s1-phy-q33/2.png" alt="graph 2: curve bending down to the u axis near u = f">
- **(C)** <img src="images/jeemain-2025-01-29-s1-phy-q33/3.png" alt="graph 3: v rising steeply to infinity as u approaches f, approaching f as u tends to infinity"> ✅
- **(D)** <img src="images/jeemain-2025-01-29-s1-phy-q33/4.png" alt="graph 4: U-shaped curve to the left of the dashed line">

**Answer:** C

**Solution:**

<img src="images/jeemain-2025-01-29-s1-phy-q33/5.png" alt="v against u: as u tends to f, v tends to plus infinity; as u tends to minus infinity, v tends to f">

Answer will be (3)


---

## Q34 · Electromagnetic Waves · OK · PDF page 5

Given below are two statements: one is labelled as <strong>Assertion (A)</strong> and the other is labelled as <strong>Reason (R).</strong>

<strong>Assertion (A) :</strong> Electromagnetic waves carry energy but not momentum.

<strong>Reason (R) :</strong> Mass of a photon is zero.

In the light of the above statements, choose the most appropriate answer from the options given below :

- **(A)** Both (A) and (R) are true but (R) is not the correct explanation of (A)
- **(B)** (A) is false but (R) is true ✅
- **(C)** Both (A) and (R) are true and (R) is the correct explanation of (A)
- **(D)** (A) is true but (R) is false

**Answer:** B

**Solution:**

$E = \frac{hc}{\lambda}$, $P = \frac{h}{\lambda}$

Photons have energy as well as momentum.

Although a photon has some equivalent mass according to $E = m_{eq}c^2$, but rest mass of a photon is zero. Answer will be (2)


---

## Q35 · Work, Energy and Power · OK · PDF page 5

A body of mass 'm' connected to massless and unstretchable string goes in vertical circle of radius 'R' under gravity g. The other end of the string is fixed at the centre of circle. If velocity at top of circular path is $n\sqrt{gR}$, where, $n \ge 1$, then ratio of kinetic energy of the body at bottom to that at top of the circle is

- **(A)** $\frac{n^2}{n^2 + 4}$
- **(B)** $\frac{n}{n + 4}$
- **(C)** $\frac{n^2 + 4}{n^2}$ ✅
- **(D)** $\frac{n + 4}{n}$

**Answer:** C

**Solution:**

<img src="images/jeemain-2025-01-29-s1-phy-q35/1.png" alt="mass m moving in a vertical circle with speed u = n root(gR) at the top and v at the bottom">

$v = \sqrt{u^2 + 2gh} = \sqrt{n^2(gR) + 2g(2R)}$

$v = \sqrt{n^2 + 4}\sqrt{gR}$

$\frac{\frac{1}{2}mv^2}{\frac{1}{2}mu^2} = \frac{\frac{1}{2}m(n^2 + 4)gR}{\frac{1}{2}m(n^2)gR} = \frac{n^2 + 4}{n^2}$

Answer will be (3)


---

## Q36 · Dual Nature of Radiation and Matter · OK · PDF page 6

Given below are two statements: one is labelled as <strong>Assertion (A)</strong> and the other is labelled as <strong>Reason (R).</strong>

<strong>Assertion (A) :</strong> Emission of electrons in photoelectric effect can be suppressed by applying a sufficiently negative electron potential to the photo-emissive substance.

<strong>Reason (R) :</strong> A negative electric potential, which stops the emission of electrons from the surface of a photoemissive substance, varies linearly with frequency of incident radiation.

In the light of the above statements, choose the most appropriate answer from the options given below :

- **(A)** Both (A) and (R) are true and (R) is the correct explanation of (A)
- **(B)** Both (A) and (R) true but (R) is not the correct explanation of (A) ✅
- **(C)** (A) is false but (R) is true
- **(D)** (A) is true but (R) is false

**Answer:** B

**Solution:**

If the opposing potential of $V_{st}$ is applied, the electrons will return back to the emitter plate.

$eV_{st} = KE_{max} = h\nu - \phi$

$V_{st} = \frac{h}{e}\left(\nu - \frac{\phi}{h}\right) \Rightarrow V_{st}$ varies linearly with the frequency of the incident light

Answer will be (2)


---

## Q37 · Units and Measurement · OK · PDF page 6

The pair of physical quantities not having same dimensions is :

- **(A)** Angular momentum and Planck's constant
- **(B)** torque and energy
- **(C)** Pressure and Young's modulus
- **(D)** Surface tension and impulse ✅

**Answer:** D

**Solution:**

$F = T\ell \Rightarrow T = \frac{F}{\ell} = \frac{M^1L^1T^{-2}}{L} = M^1L^0T^{-2}$

$J = F\Delta t = (M^1L^1T^{-2})(T) = M^1L^1T^{-1}$

Answer will be (4)


---

## Q38 · Electric Charges and Fields · OK · PDF page 7

Match <strong>List-I</strong> with <strong>List-II</strong>

<table><tr><th colspan='2'>List-I</th><th colspan='2'>List-II</th></tr><tr><td>(A)</td><td>Electric field inside (distance r $\gt$ 0 from centre) of a uniformly charged spherical shell with surface charge density $\sigma$, and radius R,</td><td>(I)</td><td>$\sigma/\varepsilon_0$</td></tr><tr><td>(B)</td><td>Electric field at distance r $\gt$ 0 from a uniformly charged infinite plane sheet with surface charge density $\sigma$.</td><td>(II)</td><td>$\sigma/2\varepsilon_0$</td></tr><tr><td>(C)</td><td>Electric field outside (distance r $\gt$ 0) from centre of a uniformly charged spherical shell with surface charge density $\sigma$, and radius R,</td><td>(III)</td><td>0</td></tr><tr><td>(D)</td><td>Electric field between 2 oppositely charged infinite plane parallel sheets with uniform surface charge density $\sigma$.</td><td>(IV)</td><td>$\frac{\sigma}{\varepsilon_0 r^2}$</td></tr></table>

Choose the correct answer from the options given below :

- **(A)** (A)-(III), (B)-(II), (C)-(IV), (D)-(I) ✅
- **(B)** (A)-(II), (B)-(I), (C)-(IV), (D)-(III)
- **(C)** (A)-(IV), (B)-(I), (C)-(III), (D)-(II)
- **(D)** (A)-(IV), (B)-(II), (C)-(III), (D)-(I)

**Answer:** A

**Solution:**

$(E_{in})_{\text{Hollow sphere}} = 0$

$(E)_{\text{plate}} = \frac{\sigma}{2\varepsilon_0}$

$(E_{out})_{\text{Hollow sphere}} = \frac{KQ}{r^2} = \frac{1}{4\pi\varepsilon_0}\frac{(\sigma)(4\pi R^2)}{r^2} = \frac{\sigma R^2}{\varepsilon_0 r^2}$

E between the plates $= \frac{\sigma}{2\varepsilon_0} + \frac{\sigma}{2\varepsilon_0} = \frac{\sigma}{\varepsilon_0}$

correct answer will be (1)


---

## Q39 · Electromagnetic Induction · OK · PDF page 7

A coil of area A and N turns is rotating with angular velocity $\omega$ in a uniform magnetic field $\vec{B}$ about an axis perpendicular to $\vec{B}$. Magnetic flux $\phi$ and induced emf $\varepsilon$ across it, at an instant when $\vec{B}$ is parallel to the plane of coil, are :

- **(A)** $\phi = AB$, $\varepsilon = NAB\omega$
- **(B)** $\phi = 0$, $\varepsilon = 0$
- **(C)** $\phi = 0$, $\varepsilon = NAB\omega$ ✅
- **(D)** $\phi = AB$, $\varepsilon = 0$

**Answer:** C

**Solution:**

<img src="images/jeemain-2025-01-29-s1-phy-q39/1.png" alt="field lines parallel to the plane of a rectangular coil">

When the plane of the armature is parallel to $\vec{B}$, $\phi = 0$

(emf) = Maximum = $NBA\omega$

Answer will be (3)


---

## Q40 · Electromagnetic Induction · NEEDS_REVIEW · PDF page 8

Consider $I_1$ and $I_2$ are the current flowing simultaneously in two nearby coils 1 & 2, respectively. If $L_1$ = self inductance of coil 1, $M_{12}$ = mutual inductance of coil 1 with respect to coil 2, then the value of induced emf in coil 1 will be

- **(A)** $\varepsilon_1 = -L_1\frac{dI_1}{dt} + M_{12}\frac{dI_2}{dt}$
- **(B)** $\varepsilon_1 = -L_1\frac{dI_1}{dt} + M_{12}\frac{dI_2}{dt}$ ✅
- **(C)** $\varepsilon_1 = -L_1\frac{dI_1}{dt} - M_{12}\frac{dI_1}{dt}$
- **(D)** $\varepsilon_1 = -L_1\frac{dI_2}{dt} - M_{12}\frac{dI_1}{dt}$

**Answer:** B

> ⚠️ Options (1) and (2) are printed identically in the Resonance PDF (both -L1 dI1/dt + M12 dI2/dt); the original option (1) was probably -L1 dI1/dt - M12 dI2/dt, the standard result. Resonance keys (2) by assuming opposite winding. Verify options and NTA key against the official paper.

**Solution:**

$(emf_1)_{net}$ = self emf + mutual emf

$(emf_1) = -L_1\frac{dI_1}{dt} - M_{12}\frac{dI_2}{dt}$

<img src="images/jeemain-2025-01-29-s1-phy-q40/1.png" alt="coils L1 and L2 connected so that current I flows through them in opposite senses">

$(emf_1)_{net}$ = self emf $-$ mutual emf

$= \left(-L_1\frac{dI_1}{dt}\right) - \left(-M_{12}\frac{dI_2}{dt}\right)$

$= -L_1\frac{dI_1}{dt} + M_{12}\frac{dI_2}{dt}$

Answer should be (2)


---

## Q41 · Units and Measurement · OK · PDF page 8

The expression given below shows the variation of velocity (v) with time (t), $v = At^2 + \frac{Bt}{C + t}$. The dimension of ABC is :

- **(A)** $[M^0L^2T^{-2}]$
- **(B)** $[M^0L^1T^{-3}]$
- **(C)** $[M^0L^1T^{-2}]$
- **(D)** $[M^0L^2T^{-3}]$ ✅

**Answer:** D

**Solution:**

$v = At^2 + \frac{Bt}{C + t}$

$[v] = At^2 \Rightarrow \frac{L}{T} = [A]T^2 \Rightarrow [A] = \frac{L}{T^3}$

$[C] = T$, $[v] = \frac{Bt}{C + t} \Rightarrow \frac{L}{T} = \frac{[B]T}{T}$

$[B] = \frac{L}{T}$

$[A][B][C] = \left(\frac{L}{T^3}\right)\left(\frac{L}{T}\right)(T) = M^0L^2T^{-3}$

Answer will be (4)


---

## Q42 · Ray Optics and Optical Instruments · NEEDS_REVIEW · PDF page 9

At the interface between two materials having refractive indices $n_1$ and $n_2$, the critical angle for reflection of an em wave is $\theta_{1C}$. The $n_2$ material is replaced by another material having refractive index $n_3$, such that the critical angle at the interface between $n_1$ and $n_3$ material is $\theta_{2C}$. If $n_3 \gt n_2 \gt n_1$; $\frac{n_2}{n_3} = \frac{2}{5}$ and $\sin\theta_{2C} - \sin\theta_{1C} = \frac{1}{2}$, then $\theta_{1C}$ is

- **(A)** $\sin^{-1}\left(\frac{1}{6n_1}\right)$
- **(B)** $\sin^{-1}\left(\frac{1}{3n_1}\right)$ ✅
- **(C)** $\sin^{-1}\left(\frac{2}{3n_1}\right)$
- **(D)** $\sin^{-1}\left(\frac{5}{6n_1}\right)$

**Answer:** B

> ⚠️ Self-contradictory: with n3 > n2 > n1, sin(theta2C) = n1/n3 < sin(theta1C) = n1/n2, so sin(theta2C) - sin(theta1C) cannot be +1/2 (gives sin(theta1C) = -5/6). Only by inverting the ratio (sin theta2C/sin theta1C = 5/2) does one get sin(theta1C) = 1/3, close to NTA's option (2) but without the n1. Not settleable.

**Solution:**

$\sin\theta_{1C} = \frac{n_1}{n_2}$

$\sin\theta_{2C} = \frac{n_1}{n_3}$

$\sin\theta_{2C} - \sin\theta_{1C} = \frac{1}{2}$

$\frac{\sin\theta_{2C}}{\sin\theta_{1C}} = \frac{n_1}{n_3} \times \frac{n_2}{n_1} = \frac{n_2}{n_3} = \frac{2}{5}$

$5\sin\theta_{2C} = 2\sin\theta_{1C}$

$\frac{2}{5}\sin\theta_{1C} - \sin\theta_{1C} = \frac{1}{2}$

$\theta_{1C} = \sin^{-1}\left(-\frac{5}{6}\right)$, which is nonsense, so the question should be Bonus.


---

## Q43 · Work, Energy and Power · OK · PDF page 9

As shown below, bob A of a pendulum having massless string of length 'R' is released from 60° to the vertical. It hits another bob B of half the mass that is at rest on a friction less table in the centre. Assuming elastic collision, the magnitude of the velocity of bob A after the collision will be (take g as acceleration due to gravity.)

<img src="images/jeemain-2025-01-29-s1-phy-q43/1.png" alt="pendulum bob A of mass m on a string of length l released at 60 degrees to the vertical; bob B of mass m/2 rests on the table directly below the support">

- **(A)** $\frac{1}{3}\sqrt{Rg}$ ✅
- **(B)** $\frac{4}{3}\sqrt{Rg}$
- **(C)** $\frac{2}{3}\sqrt{Rg}$
- **(D)** $\sqrt{Rg}$

**Answer:** A

**Solution:**

$V_A = \sqrt{2gh} = \sqrt{2gR(1 - \cos 60^\circ)} = \sqrt{gR}$

<img src="images/jeemain-2025-01-29-s1-phy-q43/2.png" alt="before: m moving with root(gR) towards m/2 at rest; after (e = 1): m/2 moves with V2, m with V1">

$0 + m\sqrt{gR} = \left(\frac{m}{2}\right)v_2 + mv_1$ ......(1)

$e = \frac{v_2 - v_1}{\sqrt{gR}} = 1$ .....(2)

Solving $v_1 = \frac{1}{3}\sqrt{gR}$, Answer will be (1)


---

## Q44 · Dual Nature of Radiation and Matter · OK · PDF page 10

If $\lambda$ and K are de Broglie wavelength and kinetic energy, respectively, of a particle with constant mass. The correct graphical representation for particle will be.

- **(A)** <img src="images/jeemain-2025-01-29-s1-phy-q44/1.png" alt="1/K against lambda: curve from the origin, concave up"> ✅
- **(B)** <img src="images/jeemain-2025-01-29-s1-phy-q44/2.png" alt="1/K against lambda: decreasing curve">
- **(C)** <img src="images/jeemain-2025-01-29-s1-phy-q44/3.png" alt="1/K against lambda: straight line through the origin">
- **(D)** <img src="images/jeemain-2025-01-29-s1-phy-q44/4.png" alt="1/K against lambda: curve from the origin, concave down">

**Answer:** A

**Solution:**

<img src="images/jeemain-2025-01-29-s1-phy-q44/5.png" alt="1/KE against lambda: parabola y proportional to x squared">

$\lambda = \frac{h}{p} = \frac{h}{\sqrt{2m(KE)}}$

$\lambda \propto \frac{1}{\sqrt{KE}} \Rightarrow \frac{1}{KE} \propto \lambda^2$

Answer will be (1)


---

## Q45 · Mechanical Properties of Solids · OK · PDF page 11

The fractional compression $\left(\frac{\Delta V}{V}\right)$ of water at the depth of 2.5 km below the sea level is \_\_\_\_\_\_ %. Given, the Bulk modulus of water = $2 \times 10^9$ N m<sup>−2</sup>, density of water = $10^3$ kg m<sup>−3</sup>, acceleration due to gravity = g = 10 m s<sup>−2</sup>.

- **(A)** 1.25 ✅
- **(B)** 1.0
- **(C)** 1.5
- **(D)** 1.75

**Answer:** A

**Solution:**

$\Delta P = (B)\left(\frac{\Delta V}{V}\right) \Rightarrow \rho gh = (B)\left(\frac{\Delta V}{V}\right)$

$\frac{\Delta V}{V} = \frac{\rho gh}{B} = \frac{10^3(10)(2.5 \times 10^3)}{2 \times 10^9} \times 100\% = 1.25\%$

Answer will be (1)


---

## Q46 · Mechanical Properties of Fluids · OK · PDF page 11

In a hydraulic lift, the surface area of the input piston is 6 cm<sup>2</sup> and that of the output piston is 1500 cm<sup>2</sup>. If 100 N force is applied to the input piston to raise the output piston by 20 cm, then the work done is \_\_\_\_\_\_ kJ.


**Answer:** 5 (± 0)

**Solution:**

$\frac{F_1}{F_2} = \frac{A_1}{A_2} \Rightarrow \frac{100}{F_2} = \frac{6}{1500} \Rightarrow F_2 = 25 \times 10^3$ N

$S_2 = 0.2$ m

$W = F_1S_1$ or $F_2S_2 = (25 \times 10^3)(0.2)$

$W = 5 \times 10^3$ J = 5 kJ, Answer is (5)


---

## Q47 · Ray Optics and Optical Instruments · OK · PDF page 11

Two light beams fall on a transparent material block at point 1 and 2 with angle $\theta_1$ and $\theta_2$, respectively, as shown in figure. After refraction, the beams intersect at point 3 which is exactly on the interface at other end of the block. Given : the distance between 1 and 2, $d = 4\sqrt{3}$ cm and $\theta_1 = \theta_2 = \cos^{-1}\left(\frac{n_2}{2n_1}\right)$, where refractive index of the block $n_2$ $\gt$ refractive index of the outside medium $n_1$, then the thickness of the block is \_\_\_\_\_\_ cm.

<img src="images/jeemain-2025-01-29-s1-phy-q47/1.png" alt="two beams strike the top face of a block of index n2 at points 1 and 2 a distance d apart, making angles theta1 and theta2 with the surface; point 3 is at the middle of the bottom face">


**Answer:** 6 (± 0)

**Solution:**

<img src="images/jeemain-2025-01-29-s1-phy-q47/2.png" alt="refracted rays from the two entry points 2 root3 cm from the centre meeting at the bottom face, block thickness h">

$n_1\sin i = n_2\sin r$

$n_1\sin(90^\circ - \theta) = n_2\sin r \Rightarrow \frac{n_1}{n_2}\cos\theta = \sin r$

$\sin r = \left(\frac{n_1}{n_2}\right)\left(\frac{n_2}{2n_1}\right) = \frac{1}{2} \Rightarrow r = 30^\circ$

$h = 2\sqrt{3}\cot 30^\circ = 6$ cm, Answer will be (6)


---

## Q48 · Motion in a Plane · OK · PDF page 12

The maximum speed of a boat in still water is 27 km/h. Now this boat is moving downstream in a river flowing at 9 km/h. A man in the boat throws a ball vertically upwards with speed of 10 m/s. Range of the ball as observed by an observer at rest on the river bank, is \_\_\_\_\_\_ cm. (take g = 10 m/s<sup>2</sup>)


**Answer:** 2000 (± 0)

> ⚠️ Checked: the PDF's 'Ans. 9' is a misprint; its own solution and our working give R = 2(10)(10)/10 = 20 m = 2000 cm

**Solution:**

<img src="images/jeemain-2025-01-29-s1-phy-q48/1.png" alt="boat moving downstream with net speed 27 + 9 = 36 km/h = 10 m/s, ball thrown up with relative speed 10 m/s, river speed 9 km/h">

$R = \frac{2u_xu_y}{g} = \frac{2(10)(10)}{10} = 20$ m = 2000 cm

Answer will be 2000


---

## Q49 · Kinetic Theory · OK · PDF page 12

A container of fixed volume contains a gas at 27°C. To double the pressure of the gas, the temperature of gas should be raised to \_\_\_\_\_\_ °C.


**Answer:** 327 (± 0)

**Solution:**

Volume = constant $\Rightarrow T \propto P$

$P \rightarrow$ 2 times $\Rightarrow T \rightarrow$ 2 times

$T_f = (300\ \text{K}) \times 2 = 600\ \text{K} = 327^\circ\text{C}$


---

## Q50 · System of Particles and Rotational Motion · OK · PDF page 12

The coordinates of a particle with respect to origin in a given reference frame is (1, 1, 1) meters. If a force of $\vec{F} = \hat{i} - \hat{j} + \hat{k}$ acts on the particle, then the magnitude of torque (with respect to origin) in z-direction is \_\_\_\_\_\_


**Answer:** 2 (± 0)

**Solution:**

$\vec{\tau} = \vec{r} \times \vec{F} = (1\hat{i} + 1\hat{j} + 1\hat{k}) \times (1\hat{i} - 1\hat{j} + 1\hat{k})$

$\vec{\tau} = \begin{vmatrix} \hat{i} & \hat{j} & \hat{k} \\ 1 & 1 & 1 \\ 1 & -1 & 1 \end{vmatrix} = 2\hat{i} + 0\hat{j} - 2\hat{k}$

Magnitude of the z-component of torque = 2
