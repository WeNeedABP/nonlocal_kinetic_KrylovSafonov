# The local small-power clock remains sharp with the full negative term

Date: 2026-11-09 UTC. Author: `/root/coefficient_potential`.
Abbreviation: LPC.
Status: **proved local genuine-copy calibration; no integrated or native obstruction**.

This note tests whether merely retaining the full negative collision
term improves BPC's local `C p` bound to `o(p)`. It does not. A common
smooth physical row and the genuine stable copy can make both even
receivers equal the coefficient-selected posterior. At that mark the
complete signed current equals its incoming information gain exactly.

The initial prior in the exact calculation has spatial Haar measure
and separated velocity atoms. Section 4 gives a finite Euclidean
approximation, with its dependence on the broad spatial scale retained.
These are frozen positive-copy/current tests. They do not satisfy or
refute the first-product-source native assumptions, and they do not
show that the integral over ALL marks or a physical-time strip is
positive.

## 1. One common row, a genuine kinetic copy, and an observed posterior

Work first in one velocity dimension with spatial coordinate on a
unit torus. Let the initial spatial coordinate be independent Haar.
Let the immutable bit have probabilities `1-epsilon` and `epsilon`.
Conditionally on tag zero take velocity zero; conditionally on tag one
take the equally weighted velocities `-a,+a`, where `a>0` will be fixed.

Fix `0<A_0<lambda<Lambda`. Choose one smooth function `q(v)` valued
in `[lambda,Lambda]`, equal to `lambda` at zero and to `Lambda` at
`-a,+a`. The physical row is

    q(v,w)=q(v),
    L_q=q(v)L_nu.                                   (LPC1)

It is pointwise common to the tags, increment-even, and has the full
stable tail. There is no tag-dependent operator. A common physical
law exists, for example by a bounded positive time change of the
velocity stable process and integration of its velocity for the
spatial motion modulo the torus. The calculation below is at its
initial physical face, after a fixed positive copy age.

Use the genuine reflected kinetic copy of amplitude `A_0` at age
`tau_*>0`. Spatial Haar removes only the observation's spatial
coordinate: its remaining velocity density is the exact symmetric
stable marginal `k` of that genuine copy. The observed densities are

    P_0(v)=(1-epsilon)k(v),
    P_1(v)=(epsilon/2)[k(v-a)+k(v+a)],
    P=P_0+P_1,
    R(v)=[k(v-a)+k(v+a)]/[2k(v)],
    u(v)/(1-u(v))=[epsilon/(1-epsilon)]R(v).         (LPC2)

The spatial density has been normalized to one. The function `R` is
positive, even, and continuous. Set

    eta_0=lambda-A_0>0,
    eta_1=Lambda-A_0,
    r=eta_1/eta_0>1.                                (LPC3)

Because the physical row is constant on each of the three incoming
velocity atoms, the observed coefficient measures are exactly
`(A_0+eta_i)P_i`. Subtracting the constant copy action therefore leaves
the strictly positive residual measures `eta_i P_i`. This subtraction
retains the entire physical negative term; it is not a zero-floor
residual convention.

## 2. Both even receivers can equal the selected posterior

The stable density is positive and continuous, with `k(a)->0` as
`a->infinity`. At the two relevant points,

    R(0)=k(a)/k(0),
    R(a)/R(0)=[k(0)+k(2a)]k(0)/[2k(a)^2]
                  ->infinity.                       (LPC4)

Fix a finite `a` large enough that the last ratio exceeds `r`.
The intermediate value theorem supplies a finite mark `w_* in (0,a)`
such that

    R(w_*)/R(0)=r.                                  (LPC5)

At output velocity zero write `u=u(0)`,
`a_u=(1-u)eta_0+u eta_1`, and let

    beta=eta_1 u/a_u.                               (LPC6)

This is the coefficient-selected posterior for the strictly positive
residual row. Its odds are `r` times the odds of `u`. The odds identity
LPC2 and the chosen mark in LPC5 give exactly

    u(w_*)=u(-w_*)=beta.                            (LPC7)

The equality holds for every `0<epsilon<1`; the mark was chosen
independently of that minority weight.

For `0<p<1`, define

    phi(u)=[u(1-u)]^p,
    f_i(u)=phi(u)+(i-u)phi'(u).

The paired COMPLETE backward collision current density is

    J_p(v,w)=sum_i eta_i P_i(v)
       [f_i(u(v))-(f_i(u(v+w))+f_i(u(v-w)))/2].      (LPC8)

This is the BPC current after the constant reference copy has been
subtracted. At the chosen output and mark, LPC7 yields

    J_p(0,w_*)
      =P(0)a_u[phi(u)+phi'(u)(beta-u)-phi(beta)].    (LPC9)

In the exact decomposition `J=G-H`, the nonnegative receiving
cross-entropy gap `H` vanishes at BOTH even receivers. Thus LPC9
has already retained the negative collision contribution. It was
not obtained by discarding a square or changing the observation
posterior at a receiver.

## 3. Sharp order in p, including a positive output/mark neighborhood

Let `U=u(1-u)`. Since
`beta(1-beta)=eta_0 eta_1 U/a_u^2`, direct substitution gives

    J_p(0,w_*)/[P(0)U^p]
      =a_u[1+p(1-2u)(eta_1-eta_0)/a_u
                    -(eta_0 eta_1/a_u^2)^p].       (LPC10)

As `epsilon downarrow0`, `u(0)` tends to zero, and this ratio tends to

    eta_0[1+p(r-1)-r^p].                            (LPC11)

It is strictly positive for every `0<p<1`. Furthermore

    lim_(p downarrow0) eta_0[1+p(r-1)-r^p]/p
        =eta_0[r-1-log r]>0.                       (LPC12)

Hence no uniform local bound `J_+<=o(p) P U^p` holds in the class
of common bounded rows with this genuine copy. This remains true
while retaining the complete strict negative residual collision.
The two constants in LPC3 and the chosen copy age and mark are fixed
before `p` and `epsilon` tend to zero.

The positivity is not confined to a single point or zero-measure mark.
Here is a convenient check. On compact velocity and mark sets define
`k_+=R(v+w)/R(v)` and `k_-=R(v-w)/R(v)`. First let the minority
weight tend to zero in LPC8, divide by `p P(v)u(v)^p`, and then let
`p` tend to zero. The resulting continuous expression is

    -(eta_0/2)[log k_++log k_-]
       +eta_1[1-(k_+^(-1)+k_-^(-1))/2].            (LPC13)

At `(v,w)=(0,w_*)` it equals the positive constant in LPC12.
These limits are uniform on a sufficiently small compact
neighborhood: the ratios stay in a fixed compact subset of
`(0,infinity)`, and `u/epsilon` and all required posterior ratios
are uniformly positive and bounded there. The elementary functions
`(x^p-1)/p` extend continuously to `log x` on that compact set.

Consequently there are a velocity interval and a finite mark interval
bounded away from zero, together with `c,p_0,epsilon_0>0`, such that

    J_p(v,w)>=c p P(v)[u(v)(1-u(v))]^p              (LPC14)

throughout those intervals for `0<p<p_0`,
`0<epsilon<epsilon_0`. The symmetric negative mark interval has the
same property. Integrating the positive part on these sets is legal
against the original full stable measure. The rest of that measure
is NOT removed from the physical row or asserted to have a favorable
sign.

## 4. A finite Euclidean approximation, with its scope explicit

The spatial Haar calculation can be approximated by honest finite
Euclidean priors, without changing the physical row or the copy.
Choose a smooth compactly supported spatial probability density `f`
with `f(0)>0`, and replace Haar by

    f_R(x)=R^(-1)f(x/R).

At the output spatial coordinate zero and each fixed output velocity,
the genuine kinetic convolution satisfies

    R P_(i,R)(0,v)->f(0)P_i(v).                     (LPC15)

Indeed write the left side as the integral of `f(-y_x/R)` against
the corresponding fixed positive-copy phase density, and use dominated
convergence. Its spatial integral is the stable velocity marginal.
The same convergence applies at the finitely many velocities in
LPC8. The coefficient measures remain exactly
`(A_0+eta_i)P_(i,R)`, because the original latent velocities and common
row have not changed.

For each fixed positive `p,epsilon` the positive densities and their
posteriors therefore give

    R J_(p,R)(0,0,w_*)->f(0)J_p(0,w_*).             (LPC16)

Taking a sufficiently large but finite `R` preserves a positive local
current of order `p` as accurately as desired. Continuity supplies an
open output/mark neighborhood for that finite example. The exact
receiver equality LPC7 is only asserted for Haar; the Euclidean
conclusion uses this proved convergence.

The approximation does not provide a uniform native phase moment or
a first-source product form. Its spatial scale may depend on the
chosen accuracy, `p`, and `epsilon`. No such dependence is suppressed
in a purported structural estimate.

## 5. What remains possible

LPC excludes an improvement to `o(p)` based only on the pointwise
bounded common row, the genuine observation, and the negative term
already contained in LPC8. Together with PFR it explains why making
`p` small is not, by itself, a fine-exponent argument.

It does NOT exclude cancellation after integrating the ENTIRE signed
current over marks and outputs, cancellation in physical time, or an
improvement using the common native field and the true product-source
history. The example's separated velocity tags are not a
first-product-source receiver. The pure-velocity native source trace
and the actual kinetic transport are additional premises, and remain
the appropriate place to seek such an improvement.

Supporting source: BPC,
`degree_one_binary_power_current_and_physical_baseline.md`,
blob `0ebe305b97559dbe0e760eb4f7559abbaa78b752`. PFR's independent
fine-rate calculation is at
`stable_tail_binary_power_fine_face_rate.md`,
blob `e1b830e39a36f871cc55e83650017ad382c39231`.
