# 28 Jun 2022 Shift 2 · Physics

30 questions, 0 flagged for review. ✅ marks the correct option. Source: `data/raw/jeemain/2022/2022-06-28-s2/resonance_Physics-v1.pdf`


---

## Q1 · Units and Measurement · OK · PDF page 2

Velocity ($v$) and acceleration (a) in two systems of units 1 and 2 are related as $v_2 = \frac{n}{m^2}v_1$ and $a_2 = \frac{a_1}{mn}$ respectively. Here m and n are constants. The relations for distance and time in two systems respectively are :

- **(A)** $\frac{n^3}{m^3}L_1 = L_2$ and $\frac{n^2}{m}T_1 = T_2$ ✅
- **(B)** $L_1 = \frac{n^4}{m^2}L_2$ and $T_1 = \frac{n^2}{m}T_2$
- **(C)** $L_1 = \frac{n^2}{m}L_2$ and $T_1 = \frac{n^4}{m^2}T_2$
- **(D)** $\frac{n^2}{m}L_1 = L_2$ and $\frac{n^4}{m^2}T_1 = T_2$

**Answer:** A

**Solution:**

$\frac{v_1}{v_2} = \frac{a_1t_1}{a_2t_2}$

$\frac{v_1}{v_2} = \frac{m^2}{n}$

$\frac{a_1}{a_2} = mn$

$\frac{m^2}{n} = mn\frac{t_1}{t_2}$

$T_2 = \frac{n^2}{m}T_1$


---

## Q2 · System of Particles and Rotational Motion · OK · PDF page 3

A ball is spun with angular acceleration $\alpha = 6t^2 - 2t$ where t is in second and $\alpha$ is in $\mathrm{rads^{-2}}$. At t = 0, the ball has angular velocity of 10 $\mathrm{rads^{-1}}$ and angular position of 4 rad. The most appropriate expression for the angular position of the ball is :

- **(A)** $\frac{3}{2}t^4 - t^2 + 10t$
- **(B)** $\frac{t^4}{2} - \frac{t^3}{3} + 10t + 4$ ✅
- **(C)** $\frac{2t^4}{3} - \frac{t^3}{6} + 10t + 12$
- **(D)** $2t^4 - \frac{t^3}{2} + 5t + 4$

**Answer:** B

**Solution:**

$\alpha = 6t^2 - 2t$

$\frac{d\omega}{dt} = 6t^2 - 2t$

$\int_{10}^{\omega} d\omega = \int_0^t (6t^2 - 2t)\,dt$

$\omega - 10 = 2t^3 - t^2$

$\frac{d\theta}{dt} = 10 + 2t^3 - t^2$

$\int_4^{\theta} d\theta = \int_0^t (10 + 2t^3 - t^2)\,dt$

$\theta - 4 = 10t + \frac{t^4}{2} - \frac{t^3}{3}$

$\theta = \frac{t^4}{2} - \frac{t^3}{3} + 10t + 4$


---

## Q3 · Work, Energy and Power · OK · PDF page 4

A block of mass 2 kg moving on a horizontal surface with speed of 4 $\mathrm{ms^{-1}}$ enters a rough surface ranging from x = 0.5 m to x = 1.5 m. The retarding force in this range of rough surface is related to distance by $F = -kx$ where k = 12 $\mathrm{Nm^{-1}}$. The speed of the block as it just crosses the rough surface will be :

- **(A)** zero
- **(B)** 1.5 $\mathrm{ms^{-1}}$
- **(C)** 2.0 $\mathrm{ms^{-1}}$ ✅
- **(D)** 2.5 $\mathrm{ms^{-1}}$

**Answer:** C

> ⚠️ The printed working drops a minus sign and a factor 2 in the integral (it should be $-6x\,dx$, giving $\frac{v^2-16}{2} = -\frac{6}{2}[2.25-0.25]$); the result v = 2 m/s is correct.

**Solution:**

$F = -kx$

$k = 12\ \mathrm{Nm^{-1}}$

$a = 6x$

$v\frac{dv}{dx} = -6x$

$\int_4^v v\,dv = \int_{0.5}^{1.5} -3x\,dx$

$\frac{v^2 - 16}{2} = \frac{6}{2}[2.25 - 0.25]$

$v^2 = -12 + 16$

$v = \sqrt{4}$

$v = 2$ m/s


---

## Q4 · System of Particles and Rotational Motion · OK · PDF page 5

A $\sqrt{34}$ m long ladder weighing 10 kg leans on a frictionless wall. Its feet rest on the floor 3 m away from the wall as shown in the figure. If $F_f$ and $F_w$ are the reaction forces of the floor and the wall, then ratio of $F_w/F_f$ will be :

(Use g = 10 m/s<sup>2</sup>.)

<img src="images/jeemain-2022-06-28-s2-phy-q4/1.png" alt="a ladder of length root 34 m leaning against a vertical wall on the right, its foot on the floor 3 m from the wall">

- **(A)** $\frac{6}{\sqrt{110}}$
- **(B)** $\frac{3}{\sqrt{113}}$
- **(C)** $\frac{3}{\sqrt{109}}$ ✅
- **(D)** $\frac{2}{\sqrt{109}}$

**Answer:** C

**Solution:**

<img src="images/jeemain-2022-06-28-s2-phy-q4/2.png" alt="free-body diagram of the ladder: wall reaction N1 horizontal at the top, floor reaction N2 upward and friction f2 towards the wall at the foot, weight mg downward at the middle; wall height 5 and base 3">

$N_1 = f_2,\ N_2 = mg$

$N_1 \times 5 = mg \times \frac{3}{2} \Rightarrow N_1 = \frac{3}{10}mg$

$R_1 = N_1 = \frac{3}{10}mg,\ R_2 = \sqrt{N_2^2 + f_2^2} = \frac{\sqrt{109}}{10}mg$

$\frac{R_1}{R_2} = \frac{3}{\sqrt{109}} = \frac{F_w}{F_f} = \frac{3}{\sqrt{109}}$


---

## Q5 · Work, Energy and Power · OK · PDF page 6

Water falls from a 40 m high dam at the rate of $9 \times 10^4$ kg per hour. Fifty percentage of gravitational potential energy can be converted into electrical energy. Using this hydro electric energy number of 100 W lamps, that can be lit, is :

(Take g = 10 $\mathrm{ms^{-2}}$)

- **(A)** 25
- **(B)** 50 ✅
- **(C)** 100
- **(D)** 18

**Answer:** B

**Solution:**

$\frac{40 \times 9 \times 10^4}{1\,\mathrm{hr}}\,g \times \frac{50}{100} = \frac{40 \times 9 \times 10^4}{3600} \times 10 \times \frac{50}{100} = 100N$

$N = 50$


---

## Q6 · Gravitation · OK · PDF page 6

Two objects of equal masses placed at certain distance from each other attracts each other with a force of F. If one-third mass of one object is transferred to the other object, then the new force will be :

- **(A)** $\frac{2}{9}F$
- **(B)** $\frac{16}{9}F$
- **(C)** $\frac{8}{9}F$ ✅
- **(D)** F

**Answer:** C

**Solution:**

$F = \frac{Gmm}{d^2}$

$F' = \frac{G\frac{2m}{3} \times \frac{4}{3}m}{d^2} = \frac{8}{9}\frac{Gmm}{d^2}$

$\frac{F'}{F} = \frac{8}{9}$

$F' = \frac{8}{9}F$


---

## Q7 · Mechanical Properties of Fluids · OK · PDF page 7

A water drop of radius 1 $\mu$m falls in a situation where the effect of buoyant force is negligible. Co-efficient of viscosity of air is $1.8 \times 10^{-5}\ \mathrm{Nsm^{-2}}$ and its density is negligible as compared to that of water $10^6\ \mathrm{gm^{-3}}$. Terminal velocity of the water drop is :

(Take acceleration due to gravity = 10 $\mathrm{ms^{-2}}$)

- **(A)** $145.4 \times 10^{-6}\ \mathrm{ms^{-1}}$
- **(B)** $118.0 \times 10^{-6}\ \mathrm{ms^{-1}}$
- **(C)** $132.6 \times 10^{-6}\ \mathrm{ms^{-1}}$
- **(D)** $123.4 \times 10^{-6}\ \mathrm{ms^{-1}}$ ✅

**Answer:** D

**Solution:**

$\frac{4}{3}\pi r^3 \rho g = 6\pi\eta r V$

$\frac{4}{3 \times 6}r^2\frac{\rho g}{\eta} = v$

$\frac{4}{3} \times \frac{10^{-12} \times 10^3 \times 10}{1.8 \times 10^{-5} \times 6}$

$v = 123.4 \times 10^{-6}$ m/s


---

## Q8 · Thermodynamics · OK · PDF page 7

A sample of an ideal gas is taken through the cyclic process ABCA as shown in figure. It absorbs, 40 J of heat during the part AB, no heat during BC and rejects 60 J of heat during CA. A work of 50 J is done on the gas during the part BC. The internal energy of the gas at A is 1560 J. The workdone by the gas during the part CA is :

<img src="images/jeemain-2022-06-28-s2-phy-q8/1.png" alt="a P-V diagram of the cycle ABCA: A at the lower right, B directly above A, C at the lower left; arrows go A to B (up), B to C (down-left along the slanted line) and C to A (right, horizontal)">

- **(A)** 20 J
- **(B)** 30 J ✅
- **(C)** $-30$ J
- **(D)** $-60$ J

**Answer:** B

> ⚠️ The printed working calls 1650 J the internal energy "at B"; it is the internal energy at C (A to B adds 40 J at constant volume, B to C adds 50 J of work on the gas). The result 30 J is unchanged.

**Solution:**

Internal energy at B point = 1600 + 50 = 1650

$\Delta U$ in CA = 1560 $-$ 1650 = $-90$

$\Delta Q$ in CA = $-60$ J

Work done $\Delta W = \Delta Q - \Delta U = -60 - (-90) = 30$


---

## Q9 · Kinetic Theory · OK · PDF page 8

What will be the effect on the root mean square velocity of oxygen molecules if the temperature is doubled and oxygen molecule dissociates into atomic oxygen ?

- **(A)** The velocity of atomic oxygen remains same
- **(B)** The velocity of atomic oxygen doubles ✅
- **(C)** The velocity of atomic oxygen becomes half
- **(D)** The velocity of atomic oxygen becomes four times

**Answer:** B

**Solution:**

*No solution in the source.*


---

## Q10 · Electric Charges and Fields · OK · PDF page 8

Two point charges A and B of magnitude $+8 \times 10^{-6}$ C and $-8 \times 10^{-6}$ C respectively are placed at a distance d apart. The electric field at the middle point O between the charges is $6.4 \times 10^4\ \mathrm{NC^{-1}}$. The distance 'd' between the point charges A and B is :

- **(A)** 2.0 m
- **(B)** 3.0 m ✅
- **(C)** 1.0 m
- **(D)** 4.0 m

**Answer:** B

> ⚠️ The printed working ends with $d^2 = 3$ m; the value is $d^2 = 9\ \mathrm{m^2}$, so d = 3 m, which is option B.

**Solution:**

E at mid point

$E = \frac{2kq}{d^2/4}$; $6.4 \times 10^4 = \frac{8kq}{d^2}$

$d^2 = \frac{8 \times k \times 8 \times 10^{-6}}{6.4 \times 10^4} = \frac{8 \times 9 \times 10^9 \times 8 \times 10^{-6}}{6.4 \times 10^4} = 3$ m


---

## Q11 · Current Electricity · OK · PDF page 8

Resistance of the wire is measured as 2 $\Omega$ and 3 $\Omega$ at 10&deg;C and 30&deg;C respectively. Temperature co-efficient of resistance of the material of the wire is :

- **(A)** 0.033 $\mathrm{^\circ C^{-1}}$ ✅
- **(B)** $-0.033\ \mathrm{^\circ C^{-1}}$
- **(C)** 0.011 $\mathrm{^\circ C^{-1}}$
- **(D)** 0.055 $\mathrm{^\circ C^{-1}}$

**Answer:** A

**Solution:**

$R = R_0(1 + \alpha\Delta T)$

$2 = R_0(1 + 10\alpha)$

$3 = R_0(1 + 30\alpha)$

$1 = 30\alpha$

$\alpha = \frac{1}{30} = 0.033$


---

## Q12 · Magnetism and Matter · OK · PDF page 9

The space inside a straight current carrying solenoid is filled with a magnetic material having magnetic susceptibility equal to $1.2 \times 10^{-5}$. What is fractional increase in the magnetic field inside solenoid with respect to air as medium inside the solenoid ?

- **(A)** $1.2 \times 10^{-5}$ ✅
- **(B)** $1.2 \times 10^{-3}$
- **(C)** $1.8 \times 10^{-3}$
- **(D)** $2.4 \times 10^{-5}$

**Answer:** A

> ⚠️ The printed working has $\mu_r = \chi - 1$; it should be $\mu_r = 1 + \chi$. The answer (fractional increase = $\chi$) is unaffected.

**Solution:**

$\chi = 1.2 \times 10^{-5}$

$\mu_r = \chi - 1$

$B = \mu ni$

$= \mu_r\mu_0 ni$


---

## Q13 · Moving Charges and Magnetism · OK · PDF page 9

Two parallel, long wires are kept 0.20 m apart in vacuum, each carrying current of x A in the same direction. If the force of attraction per meter of each wire is $2 \times 10^{-6}$ N, then the value of x is approximately :

- **(A)** 1
- **(B)** 2.4
- **(C)** 1.4 ✅
- **(D)** 2

**Answer:** C

> ⚠️ The printed working has $i^2 = \sqrt{2} = 1.4$; it should be $i^2 = 2$, so $i = \sqrt{2} = 1.4$ A. The answer is correct.

**Solution:**

$\frac{F}{\ell} = \frac{\mu_0 ii}{2\pi d}$

$2 \times 10^{-6} = \frac{4\pi^2 \times 10^{-7} i^2}{2\pi \times 0.2}$

$i^2 = \sqrt{2} = 1.4$


---

## Q14 · Electromagnetic Induction · OK · PDF page 10

A coil is placed in a time varying magnetic field. If the number of turns in the coil were to be halved and the radius of wire doubled, the electrical power dissipated due to the current induced in the coil would be :

(Assume the coil to be short circuited.)

- **(A)** Halved
- **(B)** Quadrupled ✅
- **(C)** The same
- **(D)** Doubled

**Answer:** B

**Solution:**

Resistance of coil remains same if number of turn becomes half and radius is doubled.

$E = \frac{Nd\phi}{dt} = -\frac{NAdB}{dt}$

$P = \frac{e^2}{R}$

$P \propto e^2 \propto N^2A^2 \propto N^2r^4$

$(1/2)^2(2)^4 = 2^2 = 4$


---

## Q15 · Electromagnetic Waves · OK · PDF page 10

An EM wave propagating in x-direction has a wavelength of 8 mm. The electric field vibrating y-direction has maximum magnitude of 60 $\mathrm{Vm^{-1}}$. Choose the correct equations for electric and magnetic fields if the EM wave is propagating in vacuum :

- **(A)** $E_y = 60\sin\left[\frac{\pi}{4} \times 10^3\,(x - 3 \times 10^8 t)\right]\hat{j}\ \mathrm{Vm^{-1}}$<br>$B_z = 2\sin\left[\frac{\pi}{4} \times 10^3\,(x - 3 \times 10^8 t)\right]\hat{k}\ \mathrm{T}$
- **(B)** $E_y = 60\sin\left[\frac{\pi}{4} \times 10^3\,(x - 3 \times 10^8 t)\right]\hat{j}\ \mathrm{Vm^{-1}}$<br>$B_z = 2 \times 10^{-7}\sin\left[\frac{\pi}{4} \times 10^3\,(x - 3 \times 10^8 t)\right]\hat{k}\ \mathrm{T}$ ✅
- **(C)** $E_y = 2 \times 10^{-7}\sin\left[\frac{\pi}{4} \times 10^3\,(x - 3 \times 10^8 t)\right]\hat{j}\ \mathrm{Vm^{-1}}$<br>$B_z = 60\sin\left[\frac{\pi}{4} \times 10^3\,(x - 3 \times 10^8 t)\right]\hat{k}\ \mathrm{T}$
- **(D)** $E_y = 2 \times 10^{-7}\sin\left[\frac{\pi}{4} \times 10^4\,(x - 4 \times 10^8 t)\right]\hat{j}\ \mathrm{Vm^{-1}}$<br>$B_z = 60\sin\left[\frac{\pi}{4} \times 10^4\,(x - 4 \times 10^8 t)\right]\hat{k}\ \mathrm{T}$

**Answer:** B

**Solution:**

*No solution in the source.*


---

## Q16 · Wave Optics · OK · PDF page 11

In young's double slit experiment performed using a monochromatic light of wavelength $\lambda$, when a glass plate ($\mu = 1.5$) of thickness $x\lambda$ is introduced in the path of the one of the interfering beams, the intensity at the position where the central maximum occurred previously remains unchanged. The value of $x$ will be :

- **(A)** 3
- **(B)** 2 ✅
- **(C)** 1.5
- **(D)** 0.5

**Answer:** B

**Solution:**

$\Delta x = (\mu - 1)t$

$= (1.5 - 1)x\lambda = n\lambda$  $n = 1$

$x\lambda = \frac{\lambda}{0.5}$; $x = 2$


---

## Q17 · Dual Nature of Radiation and Matter · OK · PDF page 11

Let $K_1$ and $K_2$ be the maximum kinetic energies of photo-electrons emitted when two monochromatic beams of wavelength $\lambda_1$ and $\lambda_2$, respectively are incident on a metallic surface. If $\lambda_1 = 3\lambda_2$ then :

- **(A)** $K_1 > \frac{K_2}{3}$
- **(B)** $K_1 < \frac{K_2}{3}$ ✅
- **(C)** $K_1 = \frac{K_2}{3}$
- **(D)** $K_2 = \frac{K_1}{3}$

**Answer:** B

**Solution:**

$K_1 = \frac{hc}{\lambda_1} - \phi$

$K_2 = \frac{hc}{\lambda_2} - \phi$

$\frac{K_1}{K_2} = \frac{\frac{hc}{3\lambda_2} - \phi}{\frac{hc}{\lambda_2} - \phi}$

$K_1 < \frac{K_2}{3}$


---

## Q18 · Nuclei · OK · PDF page 12

Following statements related to radioactivity are given below :

(A) Radioactivity is a random and spontaneous process and is dependent on physical and chemical conditions.

(B) The number of un-decayed nuclei in the radioactive sample decays exponentially with time.

(C) Slope of the graph of $\log_e$ (no. of undecayed nuclei) Vs. time represents the reciprocal of mean life time ($\tau$).

(D) Product of decay constant ($\lambda$) and half-life time ($T_{1/2}$) is not constant.

Choose the <b>most appropriate</b> answer from the options given below :

- **(A)** (A) and (B) only
- **(B)** (B) and (D) only
- **(C)** (B) and (C) only ✅
- **(D)** (C) and (D) only

**Answer:** C

**Solution:**

*No solution in the source.*


---

## Q19 · Semiconductor Electronics: Materials, Devices and Simple Circuits · OK · PDF page 12

In the given circuit the input voltage $V_{in}$ is shown in figure. The cut-in voltage of p-n junction diode ($D_1$ or $D_2$) is 0.6 V. Which of the following output voltage ($V_o$) waveform across the diode is <b>correct</b> ?

<img src="images/jeemain-2022-06-28-s2-phy-q19/1.png" alt="the input voltage Vin versus time, a sine wave with dashed lines at plus and minus 0.6 V, and the circuit: Vin in series with a resistor R, with diodes D1 and D2 connected in opposite directions in parallel, the output Vo taken across them">

- **(A)** <img src="images/jeemain-2022-06-28-s2-phy-q19/2.png" alt="Vo versus time: a full sine wave, positive half then negative half">
- **(B)** <img src="images/jeemain-2022-06-28-s2-phy-q19/3.png" alt="Vo versus time: only the positive half of the sine wave, zero afterwards">
- **(C)** <img src="images/jeemain-2022-06-28-s2-phy-q19/4.png" alt="Vo versus time: a flat-topped waveform just above zero, about 0.6 V high, with small notches where the input crosses zero, marked 0.6 V">
- **(D)** <img src="images/jeemain-2022-06-28-s2-phy-q19/5.png" alt="Vo versus time: a clipped waveform that rises to plus 0.6 V and falls to minus 0.6 V and is flat at those levels, marked 0.6 V on both sides"> ✅

**Answer:** D

**Solution:**

*No solution in the source.*


---

## Q20 · Electromagnetic Waves · OK · PDF page 13

Amplitude modulated wave is represented by

$V_{AM} = 10[1 + 0.4\cos(2\pi \times 10^4 t)]\cos(2\pi \times 10^7 t)$. The total bandwidth of the amplitude modulated wave is :

- **(A)** 10 kHz
- **(B)** 20 MHz
- **(C)** 20 kHz ✅
- **(D)** 10 MHz

**Answer:** C

**Solution:**

$f = \frac{\omega}{2\pi}$

Band width = 2f


---

## Q21 · Units and Measurement · OK · PDF page 13

A student in the laboratory measures thickness of a wire using screw gauge. The readings are 1.22 mm, 1.23 mm, 1.19 mm and 1.20 mm. The percentage error is $\frac{x}{121}\%$. The value of $x$ is \_\_\_\_\_\_.


**Answer:** 150 (± 0)

**Solution:**

$X_{avg} = \frac{1.19 + 1.20 + 1.22 + 1.23}{4}$

$\Delta x = \frac{0.02 + 0.01 + 0.01 + 0.02}{4} = \frac{0.06}{4}$

$\Delta x = \frac{0.03}{2} \times \frac{100}{1.21}$

$\Delta x = \frac{150}{121}$

$X = 150$


---

## Q22 · Semiconductor Electronics: Materials, Devices and Simple Circuits · OK · PDF page 13

A zener of breakdown voltage $V_Z = 8$ V and maximum zener current, $I_{ZM} = 10$ mA is subjected to an input voltage $V_i = 10$ V with series resistance R = 100 $\Omega$. In the given circuit $R_L$ represents the variable load resistance. The ratio of maximum and minimum value of $R_L$ is \_\_\_\_\_\_.

<img src="images/jeemain-2022-06-28-s2-phy-q22/1.png" alt="a circuit with a 10 V source Vi, a 100 ohm series resistor R, and a zener diode (Vz = 8 V, IzM = 10 mA) in parallel with a variable load resistance RL">


**Answer:** 2 (± 0)

> ⚠️ The printed working labels the values loosely: 8/10 k$\Omega$ is the maximum load resistance and 8/20 k$\Omega$ the minimum; the ratio 2 is correct.

**Solution:**

$R_L = \frac{8}{10} = 0.8$

$R_{max} = \frac{8}{20}$

$\frac{8}{10} \times \frac{20}{8} = 2$


---

## Q23 · Wave Optics · OK · PDF page 14

In a Young's double slit experiment, an angular width of the fringe is 0.35&deg; on a screen placed at 2 m away for particular wavelength of 450 nm. The angular width of the fringe, when whole system is immersed in a medium of refractive index 7/5, is $\frac{1}{\alpha}$. The value of $\alpha$ is \_\_\_\_\_\_.


**Answer:** 4 (± 0)

**Solution:**

*No solution in the source.*


---

## Q24 · Alternating Current · OK · PDF page 14

In the given circuit, the magnitude of $V_L$ and $V_C$ are twice that of $V_R$. Given that $f = 50$ Hz, the inductance of the coil is $\frac{1}{K\pi}$ mH. The value of K is \_\_\_\_\_\_.

<img src="images/jeemain-2022-06-28-s2-phy-q24/1.png" alt="a series circuit of a 220 V, 50 Hz source with a 5 ohm resistor (voltage VR), a capacitor C (voltage VC) and an inductor L (voltage VL)">


**Answer:** 0.01 (± 0.01)

> ⚠️ With V\_L = V\_C = 2V\_R the source voltage equals V\_R = 220 V, so I = 44 A, X\_L = 10 Ω and L = 1/(10π) H = 100/π mH, giving K = 0.01 exactly; NTA's 0 is this rounded to the nearest integer. Entered as 0.01 with tolerance 0.01, so both 0 and 0.01 are accepted. Slips in the printed working ('Hz' for the unit of L, 10^3 for 10^-3, I\_rms = 444) have been corrected.

**Solution:**

$v = \sqrt{v_R^2 + (v_L - v_C)^2}$

$v_L = v_C = 2v_R$

$v_S = v_R = 220$ V

$I_{rms} = \frac{220}{5} = 44$ A

$X_L = \frac{440}{44} = 10\,\Omega$

$L = \frac{10}{100\pi} = \frac{1}{10\pi}$ H

$\frac{1}{K\pi} \times 10^{-3} = \frac{1}{10\pi}$

$K = \frac{1}{100}$

Alternate Solutions :

$V_L = V_C = 2V_R$

$V_S = \sqrt{V_R^2 + (V_L - V_C)^2}$

$V_S = V_R = 220$

$I_{rms}(5) = 220$

$I_{rms} = 44$

$V_L = 2V_R$

$I_{rms}X_L = 440$

$X_L = \frac{440}{44} = 10$

$L = \frac{10}{100\pi} = \frac{1}{10\pi}$ H

$\frac{1}{K\pi} = \frac{100}{\pi}$

$K = 0.01$

Nearest integer zero.


---

## Q25 · Current Electricity · OK · PDF page 15

All resistances in figure are 1 $\Omega$ each. The value of current 'I' is $\frac{a}{5}$ A. The value of a is \_\_\_\_\_\_.

<img src="images/jeemain-2022-06-28-s2-phy-q25/1.png" alt="a 3 V battery with current I leaving its positive terminal through a 1 ohm resistor into a network of 1 ohm resistors arranged in a binary tree: one branch splits into two, each of which splits again, ending in eight resistors whose far ends all join at one point, which returns to the battery by a wire">


**Answer:** 8 (± 0)

**Solution:**

$R_{eq} = \frac{15}{8}$

$i = \frac{3}{\frac{15}{8}} = \frac{8}{5}$ A


---

## Q26 · Electrostatic Potential and Capacitance · OK · PDF page 16

A capacitor $C_1$ of capacitance 5 $\mu$F is charged to a potential of 30 V using a battery. The battery is then removed and the charged capacitor is connected to an uncharged capacitor $C_2$ of capacitance 10 $\mu$F as shown in figure. When the switch is closed charge flows between the capacitors. At equilibrium, the charge on the capacitor $C_2$ is \_\_\_\_\_\_ $\mu$C.

<img src="images/jeemain-2022-06-28-s2-phy-q26/1.png" alt="a switch at the top of a loop joining capacitor C1 (5 microfarad) on the left and capacitor C2 (10 microfarad) on the right">


**Answer:** 100 (± 0)

**Solution:**

$V = \frac{C_1V_1 + C_2V_2}{C_1 + C_2}$

$= \frac{5 \times 30 + 0}{5 + 10} = 10$

$Q_2 = C_2V = 10 \times 10 = 100\,\mu$C


---

## Q27 · Waves · OK · PDF page 16

A tunning fork of frequency 340 Hz resonates in the fundamental mode with an air column of length 125 cm in a cylindrical tube closed at one end. When water is slowly poured in it, the minimum height of water required for observing resonance once again is \_\_\_\_\_\_ cm.

(Velocity of sound in air is 340 $\mathrm{ms^{-1}}$)


**Answer:** 50 (± 0)

**Solution:**

<img src="images/jeemain-2022-06-28-s2-phy-q27/1.png" alt="two closed tubes: on the left the air column with the three-quarter wavelength resonance pattern (25 cm, 50 cm, 50 cm from top); on the right the same tube partly filled with water over the lowest 50 cm, leaving the pattern of 25 cm and 50 cm">


---

## Q28 · Mechanical Properties of Fluids · OK · PDF page 16

A liquid of density 750 $\mathrm{kgm^{-3}}$ flows smoothly through a horizontal pipe that tapers in cross-sectional area from $A_1 = 1.2 \times 10^{-2}\ \mathrm{m^2}$ to $A_2 = \frac{A_1}{2}$. The pressure difference between the wide and narrow sections of the pipe is 4500 Pa. The rate of flow of liquid is \_\_\_\_\_\_ $\times 10^{-3}\ \mathrm{m^3s^{-1}}$.


**Answer:** 24 (± 0)

**Solution:**

$P_1 + \frac{\rho v_1^2}{2} = P_2 + \frac{\rho v_2^2}{2}$

$P_1 - P_2 = \rho\left(\frac{v_2^2 - v_1^2}{2}\right)$

$4500 = 750\left(\frac{3v^2}{2}\right)$

$V = 24$


---

## Q29 · System of Particles and Rotational Motion · OK · PDF page 17

A uniform disc with mass M = 4 kg and radius R = 10 cm is mounted on a fixed horizontal axle as shown in figure. A block with mass m = 2 kg hangs from a massless cord that is wrapped around the rim of the disc. During the fall of the block, the cord does not slip and there is no friction at the axle. The tension in the cord is \_\_\_\_\_\_ N.

(Take g = 10 $\mathrm{ms^{-2}}$)

<img src="images/jeemain-2022-06-28-s2-phy-q29/1.png" alt="a disc of mass M mounted on a horizontal axle fixed to a wall at the left, with a cord wrapped round its rim and a block of mass m hanging from the cord">


**Answer:** 10 (± 0)

**Solution:**

$\tau = I\alpha$

$= \frac{Mr^2}{2}\alpha$

$\alpha = \frac{T}{2r} = \frac{T}{2 \times 0.1} = 5T$

$2g - T = 2a = 2 \times 0.1 \times \alpha$

$20 - T = 0.2 \times 5T$

$20 = 2T$

$T = 10$ N


---

## Q30 · Motion in a Straight Line · OK · PDF page 17

A car covers AB distance with first one-third at velocity $v_1\ \mathrm{ms^{-1}}$, second one-third at $v_2\ \mathrm{ms^{-1}}$ and last one-third at $v_3\ \mathrm{ms^{-1}}$. If $v_3 = 3v_1$, $v_2 = 2v_1$ and $v_1 = 11\ \mathrm{ms^{-1}}$ then the average velocity of the car is \_\_\_\_\_\_ $\mathrm{ms^{-1}}$.

<img src="images/jeemain-2022-06-28-s2-phy-q30/1.png" alt="a straight line from A to B divided into three equal parts, traversed at velocities v1, v2 and v3">


**Answer:** 18 (± 0)

**Solution:**

$V_{avg} = \frac{3d}{\frac{d}{11} + \frac{d}{22} + \frac{d}{33}} = \frac{3}{\frac{6 + 3 + 2}{66}} = 18$ m/s
