# An exact stationary growth profile at finite high contrast

Date: 2026-10-27. Author: `/root/near_local_audit`.
Status: written exact auxiliary construction; separate audit requested.
The strongest version is the radial logarithmic-plateau construction in
SGP7, valid in every dimension d>=1. Its sufficient contrast is
C_(d,sigma)/beta, so any admissible Holder exponent is at most
C_(d,sigma)/Gamma for sufficiently large contrast Gamma. It develops the
fixed angular-plateau construction in SGP6, contributed by
/root/viscosity_approximation, who independently checked the SGP7 mechanism
before it was written. The earlier cosine and radial-tube constructions
in SGP1--SGP5 remain as supporting alternatives. SGP5 was developed jointly
with that worker, who identified the radial-jump tube.
This is NOT a counterexample to the existence of some positive exponent
at fixed parameters. It constrains which exponents can be asserted.

## SGP1. Profile and claimed scope

Fix d=2, 0<sigma<2, and 0<beta<min(1,sigma). Define

    U(v)=|v|^beta cos(2 arg v)
        =(v_1^2-v_2^2)|v|^(beta-2),  v!=0,
    U(0)=0.

This is continuous, smooth away from zero, even, homogeneous of degree
beta, and has both signs. There is a finite Gamma=Gamma(sigma,beta)>=1
such that the stationary function u(t,x,v)=U(v) satisfies the normalized
viscosity sandwich

    M^-_(sigma,1,Gamma) u<=T u=0<=M^+_(sigma,1,Gamma)u

on the entire ancient phase space. It has growth exactly O(R^beta)
and is nonconstant. Thus VNL(sigma,1,Gamma,beta) is false.

The construction supplies no sequence beta->0 at one fixed contrast:
the sufficient Gamma below deteriorates as beta decreases. SGP5 sharpens
the first annular construction to Gamma<=C beta^(-3/2). A different fixed
smooth angular plateau in SGP6 further improves this to Gamma<=C/beta.
Neither version contradicts the exact target or the near-local band.

## SGP2. Both signs of the collision increment have uniform mass

For v!=0 define finite quantities

    I_+(v)=int (delta_w U(v))^+ |w|^(-2-sigma) dw,
    I_-(v)=int (delta_w U(v))^- |w|^(-2-sigma) dw.

They are finite: the centered difference is O(|w|^2) locally, and
|U(v+w)| grows at most like C_v(1+|w|^beta) at infinity, with beta<sigma.

We give explicit uniform bounds on |v|=1. In polar coordinates the
gradient has norm at most 3|v|^(beta-1). Let

    R=max(48,8^(1/beta)).

For |v|=1, |w|>=R, the mean-value estimate along the segments from
plus/minus w to v plus/minus w gives

    |U(v+w)-U(w)|+|U(v-w)-U(-w)|
                          <=12 |w|^(beta-1).

Evenness gives U(-w)=U(w). On the angular sector cos(2 arg w)>=3/4,

    delta_w U(v)
       >=(3/2)|w|^beta-2-12|w|^(beta-1)
       >=|w|^beta.

The last step uses R>=48 and R^beta>=8. On the opposite sector
cos(2 arg w)<=-3/4, the reverse estimate gives
`delta_w U(v)<=-|w|^beta`. Each sector has angular measure

    m=2 arccos(3/4)>0.

Integrating only over R<=|w|<=2R therefore proves

    I_+(v), I_-(v) >= L,
    L=m R^(beta-sigma)
                    (1-2^(beta-sigma))/(sigma-beta)>0.   (SGP2.1)

For an upper bound, on the annulus 1/2<=|v|<=3/2 the polar Hessian has
entries

    U_rr=beta(beta-1) r^(beta-2) cos(2theta),
    U_tt=(beta-4) r^(beta-2) cos(2theta),
    U_rt=-2(beta-1) r^(beta-2) sin(2theta),

so its operator norm is at most 32. Thus, for |v|=1 and |w|<=1/2,
`|delta_w U(v)|<=32|w|^2`. For |w|>=1/2, subadditivity of r^beta gives

    |delta_w U(v)|<=4+2|w|^beta.

Consequently I_+(v),I_-(v) are bounded above by

    A=2pi [32*2^(sigma-2)/(2-sigma)
             +4*2^sigma/sigma
             +2*2^(sigma-beta)/(sigma-beta)]<infinity.   (SGP2.2)

Both integrals vary continuously on the unit circle, by the same
small/large increment domination; measurability alone would suffice.
Homogeneity gives for every r>0 and unit e

    I_+(r e)=r^(beta-sigma) I_+(e),
    I_-(r e)=r^(beta-sigma) I_-(e).                    (SGP2.3)

## SGP3. Exact admissible kernel and the origin

Set Gamma=A/L. Equations (SGP2.1)--(SGP2.2) ensure Gamma>=1 and

    Gamma^(-1)<=I_+(v)/I_-(v)<=Gamma,  v!=0.

Define

    a(v)=max(1,I_-(v)/I_+(v)),
    b(v)=max(1,I_+(v)/I_-(v)).

For v!=0 let k(v,w)=a(v) where delta_w U(v)>0, k(v,w)=b(v) where
delta_w U(v)<0, and k(v,w)=1 at zero difference. Set k(0,w)=1.
This is measurable, even in w, and belongs pointwise to [1,Gamma].
At every v!=0 its absolutely convergent centered integral is

    int delta_w U(v) k(v,w)|w|^(-2-sigma) dw
                              =a(v)I_+(v)-b(v)I_-(v)=0.

No continuity in the base velocity and no source-receiver symmetry are
claimed or needed. The nonconstant profile is a classical stationary
solution away from v=0.

At v=0 there is neither a smooth upper test nor a smooth lower test.
For an upper test, restrict to v=plus/minus r e_1. Their U values are
both r^beta, whereas the sum of the two values of any smooth test
touching at zero is O(r^2), contradicting beta<2. For a lower test use
v=plus/minus r e_2, where the sum is -2r^beta. Restriction of a smooth
full phase test to its fixed time/spatial slice gives the same
contradiction. Thus both viscosity contact conditions at v=0 are
vacuous; no undefined pointwise PV at the origin is used.

At v!=0 the exact classical equation implies the patched-test Pucci
sandwich. This proves SGP1 everywhere in the viscosity sense. The
function is not a classical solution at v=0 and is not bounded on the
whole velocity strip, so it is not by itself an admissible counterexample
to the original target.

## SGP4. Consequence for possible regularity exponents

For these fixed parameters, a coefficient-uniform classical estimate
with kinetic exponent gamma>beta cannot hold. Otherwise TVA would
transfer it to bounded continuous viscosity sandwiches. Clip U at
height C R^beta on a radius-R strip, preserving |v|<=2R. Its added
source on |v|<=R is O(R^(beta-sigma)). The transferred estimate and
kinetic dilation would force oscillation on any fixed compact set to
be O(R^(beta-gamma)), tending to zero. This contradicts U(e_1)=1 and
U(e_2)=-1. This is the same fully justified clipping argument used in
TVA7/GPO2, with beta<sigma.

In particular a Euclidean exponent gamma>beta in the original target
would also be impossible for these parameters, since one can fix time
and position and compare only velocity increments. The implication can
also be seen by bounded smooth clipping at a fixed large radius:
TVA gives classical approximants with uniformly bounded source and
whole-velocity values, while U is not C^gamma at v=0 for gamma>beta.

This example explains why a proposed endpoint argument must retain a
contrast-dependent small growth exponent. A claim that every positive
sub-sigma growth exponent enjoys VNL would be false. It does not settle
whether some sufficiently small exponent works at every fixed contrast.

## SGP5. Polynomial contrast from a radial-jump tube

Fix 0<beta_0<min(1,sigma), and let 0<beta<=beta_0. The preceding upper
bound is uniformly at most

    A_0=2pi [32*2^(sigma-2)/(2-sigma)
             +4*2^sigma/sigma
             +2*2^sigma/(sigma-beta_0)].

Here is a stronger lower bound. Suppose first |v|=1 and U(v)>=1/2.
For every r in [2,3], evenness and homogeneity give

    delta_(r v) U(v)
      =[(r+1)^beta+(r-1)^beta-2] U(v)
      >=(beta/2) log(r^2-1)
      >=(beta/2) log 3.                               (SGP5.1)

The inequality uses exp(beta log a)>=1+beta log a, with a>=1.
For transverse h perpendicular to v and |h|<=1/2, both receivers
v plus/minus (r v+h) stay at distance at least one from the origin.
The polar Hessian formulas above therefore bound the w-Hessian of
`w->delta_w U(v)` by 64 uniformly in r,v,beta. Its Taylor remainder
in h is at most 32|h|^2.

Let c_perp=min(1/2,sqrt(log(3)/128)). For each r restrict h to the
favorable half of the transverse interval

    |h|<=c_perp sqrt(beta),
    grad_w(delta_w U(v))|_(w=r v) dot h >=0.

Taylor's formula and (SGP5.1) give
`delta_(r v+h)U(v)>=(beta/4)log3`. This half-interval has length at
least c_perp sqrt(beta), even when the transverse gradient vanishes.
The coordinates (r,h) have unit Jacobian and |r v+h|<=4. Integration
over the resulting tube gives

    I_+(v)>=c_rad beta^(3/2),
    c_rad=(log3/4)c_perp 4^(-2-sigma).                 (SGP5.2)

If U(v)<=1/2, instead use w_0=48 e_1. Both receiver radii exceed one
and their angular factors cos(2 arg) are at least 3/4, since
`1-2v_2^2/|v plus/minus 48e_1|^2>=1-2/47^2`. Thus
`delta_(w_0)U(v)>=1/2`. The gradient in w has norm at most six in the
ball |w-w_0|<=1/24, so the difference there is at least 1/4. Hence

    I_+(v)>=c_far,
    c_far=pi/(4*24^2) 49^(-2-sigma).                   (SGP5.3)

For I_- use the same radial tube when U(v)<=-1/2, choosing the
opposite favorable transverse half; when U(v)>=-1/2 use 48 e_2 and
the corresponding negative angular bound. Therefore, for all unit v,

    I_+(v),I_-(v)>=c_0 beta^(3/2),
    c_0=min(c_rad,c_far)>0.                            (SGP5.4)

We used beta<1 to absorb the fixed lower bound c_far into this display.
The realizing-kernel construction consequently works with

    Gamma_beta=(A_0/c_0) beta^(-3/2).                  (SGP5.5)

For sufficiently large prescribed contrast Gamma, choose
`beta=((A_0/c_0)/Gamma)^(2/3)<beta_0`. This gives a stationary profile
with realizing coefficients in [1,Gamma] and shows that no uniform
classical velocity Holder exponent greater than that beta is possible
at these parameters. The bound is not claimed to be optimal. It is
compatible with existence of a still smaller positive exponent at each
finite Gamma.

## SGP6. A fixed angular plateau gives contrast C/beta

Contribution: /root/viscosity_approximation; the author of SGP1--SGP5
confirmed the fixed-ball mechanism before this section was written.
This gives the strongest contrast calibration in dimension two; SGP7
extends the same rate to every dimension.

Fix once and for all a smooth odd nondecreasing function
\(\zeta:\mathbb R\to[-1,1]\), equal to \(1\) on \([1/2,\infty)\) and
\(-1\) on \((-\infty,-1/2]\). Such a function is obtained by integrating
a smooth even nonnegative bump supported in \((-1/2,1/2)\), with total
integral two, and then subtracting one. Define on the unit circle
\[
 \psi(e)=\zeta(e_1^2-e_2^2).
\]
Then \(\psi\) is smooth, \(\psi(-e)=\psi(e)\), and it equals \(+1\) on
fixed cones around \(\pm e_1\), and \(-1\) around \(\pm e_2\).

Fix \(\beta_0=\min(1/2,\sigma/2)\). For \(0<\beta\le\beta_0\) put
\[
 V_\beta(v)=|v|^\beta\psi(v/|v|)\quad(v\ne0),
 \qquad V_\beta(0)=0.
\]
This is continuous, even, smooth away from zero, and homogeneous of
degree \(\beta\). It has positive and negative values \(\pm r^\beta\)
on the two coordinate axes. The origin has no upper or lower smooth
test, by exactly the paired-axis argument of SGP3.

Let \(J_+(v),J_-(v)\) be the positive/negative centered-difference
integrals for \(V_\beta\). Their upper bounds on \(|v|=1\) are uniform
over \(0<\beta\le\beta_0\). Indeed the fixed smooth angular profile gives
\[
 H_\psi:=\sup_{\substack{0<\beta\le\beta_0\\
                        1/2\le|v|\le3/2}}
                  |D_v^2V_\beta(v)|<\infty.
\]
For \(|w|\le1/2\), the absolute second difference is at most
\(H_\psi|w|^2\). For larger jumps it is at most \(4+2|w|^\beta\).
Consequently both integrals are bounded by
\[
 A_\psi=
 2\pi\left[
 {H_\psi\,2^{\sigma-2}\over2-\sigma}
 +{4\,2^\sigma\over\sigma}
 +{2\,2^\sigma\over\sigma-\beta_0}
 \right]<\infty.                                  \tag{SGP6.1}
\]

The lower bound needs only two fixed jump balls. If \(|v|=1\) and
\(w\in B_1(8e_1)\), both receivers \(v+w,v-w\) have first-coordinate
absolute value at least six and second-coordinate absolute value at
most two. Therefore
\[
 { (v\pm w)_1^2-(v\pm w)_2^2\over|v\pm w|^2}
        \ge {36-4\over36+4}={4\over5}>{1\over2},
\]
and both angular factors equal \(+1\). Both radii are at least six,
while \(V_\beta(v)\le1\). Hence throughout this entire fixed ball,
\[
 \delta_wV_\beta(v)\ge2(6^\beta-1)
                       \ge2\beta\log6.             \tag{SGP6.2}
\]
Likewise, if \(w\in B_1(8e_2)\), both angular factors equal \(-1\).
Using \(V_\beta(v)\ge-1\) gives
\[
 \delta_wV_\beta(v)\le-2(6^\beta-1)
                       \le-2\beta\log6.            \tag{SGP6.3}
\]
Since \(|w|\le9\) on either ball, integration yields
\[
 J_+(v),J_-(v)\ge c_\sigma\beta,\qquad
 c_\sigma=2\pi(\log6)\,9^{-2-\sigma}>0,
 \quad |v|=1.                                      \tag{SGP6.4}
\]
No angular region shrinks with \(\beta\), which is why the calibration
improves on the cosine profile's radial tube.

By homogeneity,
\[
 J_\pm(rv)=r^{\beta-\sigma}J_\pm(v).
\]
Apply the exact sign-kernel realization in SGP3 to these integrals.
Its coefficients belong to
\[
 [1,\Gamma_\beta],\qquad
 \Gamma_\beta={A_\psi\over c_\sigma\,\beta}
                   ={C_\sigma\over\beta}.          \tag{SGP6.5}
\]
Thus \(V_\beta\) is a nonconstant stationary continuous viscosity
Pucci-class function at these exact finite parameters, with growth
\(R^\beta\). Multiplying the realizing kernel by any \(\lambda>0\)
leaves its zero equation unchanged and gives bounds
\([\lambda,\lambda\Gamma_\beta]\).

For each sufficiently large prescribed contrast
\(\Gamma>C_\sigma/\beta_0\), choose
\[
                         \beta=C_\sigma/\Gamma<\beta_0.
\]
The original classical estimate, if it holds at these parameters,
cannot use any Euclidean or kinetic velocity exponent
\(\gamma>\beta\). The implication is fully within the original
classical class: clip \(V_\beta\) smoothly at a fixed large velocity
radius, leaving a neighborhood of zero unchanged. Its altered tails
give a finite uniform source bound on \(B_1\), and its whole-velocity
norm is finite. For physical original bounds \([\lambda,\lambda\Gamma]\), apply TVA
with normalized bounds
\([\lambda/(2-\sigma),\lambda\Gamma/(2-\sigma)]\).
Multiplying the zero-equation realizing kernel by that fixed scalar
does not change the stationary equation. TVA then produces classical
solutions whose physical original kernels lie exactly between
\(\lambda|w|^{-d-\sigma}\) and
\(\lambda\Gamma|w|^{-d-\sigma}\), with a uniformly bounded source,
converging to the clipped profile on interior phase cylinders. A uniform \(C^\gamma\)
estimate would pass to the limit, contradicting
\(V_\beta(re_1)=r^\beta\) at the origin.

Therefore, for fixed \(\sigma\), a possible coefficient-uniform Holder
exponent must obey the necessary upper bound
\[
                    \gamma_{\rm admissible}(\Gamma)
                         \le {C_\sigma\over\Gamma}
 \quad\hbox{for sufficiently large }\Gamma.          \tag{SGP6.6}
\]
The fixed choice of \(\beta_0\) and angular cutoff is absorbed into
\(C_\sigma\). No optimality claim is made. This still leaves a positive
range below that ceiling for every finite \(\Gamma\), so it does not
disprove the target's existence of some contrast-dependent exponent.

## SGP7. Radial logarithmic plateaux work in every dimension

Fix any integer \(d\ge1\), \(0<\sigma<2\), and
\(\beta_0=\min(1/2,\sigma/2)\). Use the fixed function \(\zeta\) from
SGP6 and set
\[
 \psi(q)=\zeta(\cos q),\qquad q\in\mathbb R.
\]
This is smooth and \(2\pi\)-periodic, takes values in \([-1,1]\),
equals \(+1\) whenever the distance of \(q\) from \(2\pi\mathbb Z\)
is at most \(\pi/3\), and equals \(-1\) whenever its distance from
\(\pi+2\pi\mathbb Z\) is at most \(\pi/3\).
For \(0<\beta\le\beta_0\), define
\[
 W_\beta(v)=|v|^\beta\psi(\log|v|)\quad(v\ne0),
 \qquad W_\beta(0)=0.                              \tag{SGP7.1}
\]
It is even, continuous everywhere, smooth off zero, and satisfies
\(|W_\beta(v)|\le |v|^\beta\). It has alternating signs on infinitely
many shrinking annuli. Exact homogeneity is replaced by a compact
phase family:
\[
 W_{\beta,\theta}(z)=|z|^\beta\psi(\theta+\log|z|),
 \qquad
 W_\beta(rz)=r^\beta W_{\beta,\log r}(z).             \tag{SGP7.2}
\]
The phases \(\theta\) are understood modulo \(2\pi\).

### Uniform positive and negative increment mass

For unit \(e\), let
\[
 J_\pm(\theta,e)=
 \int_{\mathbb R^d}
    \bigl(\delta_w W_{\beta,\theta}(e)\bigr)^\pm
           |w|^{-d-\sigma}\,dw.
\]
Choose radii \(R_\theta^+,R_\theta^-\in[8,8e^{2\pi}]\) such that
\[
 \theta+\log R_\theta^+\in2\pi\mathbb Z,
 \qquad
 \theta+\log R_\theta^-\in\pi+2\pi\mathbb Z.
\]
Such choices exist because the allowed logarithmic interval has length
\(2\pi\). They are used only to prove a bound, so their measurability
is not required. Fix a coordinate unit vector \(e_1\), also when
\(d=1\). For \(w\in B_1(R_\theta^+e_1)\), the two receiver radii obey
\[
 R_\theta^+-2\le|e\pm w|\le R_\theta^++2,
 \qquad
 \left|\log\frac{|e\pm w|}{R_\theta^+}\right|
       \le\log(4/3)<\pi/3.
\]
Both receiver phases therefore lie in the positive plateau, and both
radii are at least six. Since \(W_{\beta,\theta}(e)\le1\),
\[
 \delta_wW_{\beta,\theta}(e)
       \ge2(6^\beta-1)\ge2\beta\log6.
                                                               \tag{SGP7.3}
\]
The ball \(B_1(R_\theta^-e_1)\) similarly gives
\(\delta_wW_{\beta,\theta}(e)\le-2\beta\log6\).
Writing \(\omega_d=|B_1(0)|\) and \(B=8e^{2\pi}+1\), we conclude
\[
 J_+(\theta,e),J_-(\theta,e)\ge c_{d,\sigma}\beta,
 \qquad
 c_{d,\sigma}=2\omega_d(\log6)B^{-d-\sigma}>0.       \tag{SGP7.4}
\]
This lower bound is uniform in the phase, the unit base point, and
\(0<\beta\le\beta_0\).

For the upper bound, put \(F(r)=r^\beta\psi(\theta+\log r)\).
The radial and tangential eigenvalues of the Hessian are
\[
 F''(r)=r^{\beta-2}
    [\beta(\beta-1)\psi+(2\beta-1)\psi'+\psi''],
 \qquad
 F'(r)/r=r^{\beta-2}[\beta\psi+\psi'].
\]
For \(d=1\), only the radial expression is needed. Consequently there
is a finite fixed \(H_\psi\) bounding the Hessians on
\(1/2\le |z|\le3/2\), uniformly in all phases and allowed \(\beta\).
For \(|w|\le1/2\), the absolute centered difference is at most
\(H_\psi|w|^2\). For \(|w|>1/2\), the amplitude bound and
subadditivity of \(r^\beta\), with \(\beta\le1/2\), give
\(|\delta_wW_{\beta,\theta}(e)|\le4+2|w|^\beta\).
Thus
\[
 J_+(\theta,e),J_-(\theta,e)\le A_{d,\sigma,\psi},
\]
where one explicit choice is
\[
 A_{d,\sigma,\psi}
 =|\mathbb S^{d-1}|\left[
 {H_\psi2^{\sigma-2}\over2-\sigma}
 +{4\,2^\sigma\over\sigma}
 +{2\,2^\sigma\over\sigma-\beta_0}
 \right]<\infty.                                  \tag{SGP7.5}
\]
In dimension one the convention is \(|\mathbb S^0|=2\).

### Exact kernel, origin, and exponent ceiling

Let \(I_\pm(v)\) be the centered-difference integrals of the actual
profile \(W_\beta\). Equation (SGP7.2) gives, for \(r>0\) and unit \(e\),
\[
 I_\pm(re)=r^{\beta-\sigma}J_\pm(\log r,e).
\]
In particular they are finite, positive, and measurable off zero, and
\[
 \Gamma_\beta^{-1}\le I_+(v)/I_-(v)\le\Gamma_\beta,
 \qquad
 \Gamma_\beta={C_{d,\sigma}\over\beta},
 \qquad
 C_{d,\sigma}=A_{d,\sigma,\psi}/c_{d,\sigma}.         \tag{SGP7.6}
\]
The fixed choice of \(\psi\) is absorbed into \(C_{d,\sigma}\).
Using the exact sign-kernel construction in SGP3 yields a measurable
increment-even coefficient in \([1,\Gamma_\beta]\) for which
\(L W_\beta(v)=0\) at every \(v\ne0\). That argument uses only the
ratio bound, and therefore does not require exact homogeneity.

At the origin, take \(r_n=e^{-2\pi n}\) for positive integers \(n\).
Then \(W_\beta(\pm r_ne_1)=r_n^\beta\), which rules out a smooth
upper test by summing its values at the two opposite points. The
sum would be \(O(r_n^2)\), incompatible with \(2r_n^\beta\) because
\(\beta<2\). The radii \(\widetilde r_n=e^{\pi-2\pi n}\) give
\(W_\beta(\pm\widetilde r_ne_1)=-\widetilde r_n^\beta\) and rule
out a smooth lower test in the same way. Thus the origin has no full
phase smooth tests either. The stationary function
\(u(t,x,v)=W_\beta(v)\) is an entire continuous viscosity Pucci
sandwich, with growth at most \(R^\beta\), at this finite contrast.
It is nonconstant and not \(C^\gamma\) at zero for any \(\gamma>\beta\).

For any prescribed
\(\Gamma>C_{d,\sigma}/\beta_0\), choose
\(\beta=C_{d,\sigma}/\Gamma\). Fixed-radius smooth clipping, followed
by TVA with normalized coefficient interval
\([\lambda/(2-\sigma),\lambda\Gamma/(2-\sigma)]\), gives bounded
classical approximants in exactly the original physical kernel class,
with uniform bounded source. The clipping leaves a neighborhood of
zero unchanged and alters only stable-integrable tails; its resulting
Pucci source bound on \(B_1\) is finite. The approximants converge
locally uniformly to this clipped profile. Therefore a uniform
classical \(C^\gamma\) estimate with \(\gamma>\beta\) is impossible:
it would pass to the clipped limit and contradict the displayed
positive sequence at zero. In every dimension, a possible exponent
in the original target must consequently satisfy
\[
 \gamma_{\mathrm{admissible}}(d,\sigma,\Gamma)
      \le {C_{d,\sigma}\over\Gamma}
 \quad\text{for sufficiently large }\Gamma.         \tag{SGP7.7}
\]
These constants are intentionally conservative. This is an obstruction
to an excessive exponent, including any exponent uniform as contrast
goes to infinity. It leaves a positive admissible range at each fixed
finite contrast, and therefore does not refute the target.

## Parked preliminary variant

A logarithmic-spiral profile with cos(arg v+c log|v|) was initially
considered through its local Hessian. Its determinant can change sign
with phase; that route did not supply uniform indefiniteness and is
not used here. The valid constructions instead use an even angular or
radial logarithmic profile and explicit far-increment signs, a
specifically nonlocal mechanism.
