# Unscaled height and original jump energy under finite quadratic row controls

Date: 22 November 2026. Author: `/root/original_communication`.
Identifier: **FQC35**.
Status: written auxiliary lemma; independent reconstruction requested.
It does not establish same-calendar-time spatial communication.

## 1. Scope and provenance

The concave-power scalar mechanism is already present in CPR,
`research/legacy-root/notes/2026-10-26b/concave_power_reset_energy_20261026b.md`,
blob `fab83c089f16c6950eca247eed7decfdac9ec80f`. HMR35 applies it to
independently scheduled full receiving resets and retains an UNSCALED
height moment. SGB30, blob `7bddf8446f0da8f6241d5a385b9bf5856389ba5e`,
already deletes large jumps after an exact Borel graph has been obtained.

The useful formulation here is quantitative before that exact-graph
limit: a finite quadratic change of the entire original mark row retains
an unscaled height moment AND an explicit vanishing bound for the
ORIGINAL squared exponential jump energy on the changed source law.
The relative change may extend down to arbitrarily small marks. No
bounded-change-of-measure estimate is substituted for the source calculation.

Use one actual classical field F>=0, H=1+F, and an original source bound

    G F <= A,      G=Y+L_k,      A>=0,                     (FQ1)

on the live source domain. All full receiving values are the same original
field. The original row is increment-even and stable-comparable, with
sigma in (0,2). A changed actual law is required to have generator

    G_theta phi = G phi + integral theta(z,w)
                                   [phi(z+w)-phi(z)] K(z,dw),  (FQ2)

where theta>=-1. Predictable dependence on actual history is allowed.
The correction in (FQ2) is UNCOMPENSATED. In a compensated convention,
its corresponding drift integral must be retained. Merely changing the
compensated jump intensity and dropping that drift is a different law.

Assume that the indicated changed law exists on the fixed classical
stage, stopped at the true source exit. A standard likelihood construction
can supply it for bounded predictable relative changes with finite
quadratic rate, but existence is not inferred from weak path convergence.
All estimates below are statements on this actual law.

## 2. The exact scalar control price

For 0<p<1 define

    D_p(a,b)=a^p+p a^(p-1)(b-a)-b^p >=0.

Fix eta in (0,1), and write q=1-eta. Put

    Psi_(p,eta)(theta)
      =q(1-p)(1+theta/q)_+^(1/(1-p))
          -q(1-p)-theta.                                (FQ3)

Then Psi is nonnegative, vanishes to second order at theta=0, and for
all a,b>0 and theta>=-1,

    theta(b^p-a^p)-q D_p(a,b)
                <= a^p Psi_(p,eta)(theta).                (FQ4)

To prove it, divide by a^p and set u=b/a. The expression to maximize is

    (q+theta)u^p-qp u-q(1-p)-theta.

If q+theta>0 its maximizer is u=(1+theta/q)^(1/(1-p)); substitution gives
FQ3. If q+theta<=0 the supremum over u>=0 is attained at u=0 and gives
the positive-part branch in FQ3. Thus FQ4 also covers complete deletion
theta=-1 without imposing the incorrect restriction theta>=-(1-eta).

For every fixed M<infinity there is a finite C_(p,eta,M) such that

    0<=Psi_(p,eta)(theta)<=C_(p,eta,M) theta^2
                    for -1<=theta<=M.                   (FQ5)

This follows from its quadratic Taylor expansion near zero and continuity
on the remaining compact interval. In particular finite quadratic rate
is enough for the source calculation; finite total change intensity is
not necessary at the small marks.

## 3. Actual stopped height and retained original deficit

Let

    D(z)=integral D_p(H(z),H(z+w)) K(z,dw),
    Xi(z)=integral Psi_(p,eta)(theta(z,w)) K(z,dw).

The original concave chain and FQ4 give the pointwise inequality

    G_theta H^p <= p A - eta D + Xi H^p.             (FQ6)

Assume Xi<=Xi_* on the actual live sources, and let the actual initial
moment be m=E H(start)^p. For a source horizon at most T, true stopped
Dynkin and Gronwall yield

    E H(t wedge exit)^p <= exp(Xi_* T)(m+pAT),        (FQ7)
    eta E integral_before_exit D dt
                         <= exp(Xi_* T)(m+pAT).      (FQ8)

For FQ8, the integrated source bound gives
`E H_stopped^p+eta E int D <=m+pAT+Xi_* int E[1_live H^p]`.
The same scalar comparison bounds its entire right side by
`exp(Xi_* T)(m+pAT)` (or use the exact solution of y'=pA+Xi_* y).
The true terminal/exit height is nonnegative and is dropped only after
this identity. Exited paths are not revived. The reset or deletion law
has not been called the original law: D still evaluates the ORIGINAL
complete row on the actual changed sources.

The calculation is first made at a fixed classical stage with localization.
The original full tails remain in D and in FQ1. Pass positive deficit
integrals by Fatou in the established stage order. A finite quadratic
small-mark correction has an integrable first compensated moment by
Cauchy--Schwarz, since integral_(|w|<=1)|w|^2 K is finite. Large-mark
integrability and the native subcritical height growth remain explicit
requirements, as in HMR35; a bounded relative change preserves them.

## 4. The same budget pays the original exponential energy at order alpha^p

The elementary inequality

    D_p(a,b)>=(1-p)(a^(p/2)-b^(p/2))^2             (FQ9)

holds for all positive a,b. After division by a^p, the remaining inequality
is

    p u+2(1-p)u^(p/2)>=(2-p)u^p,

which is weighted arithmetic--geometric mean with weights
`p/(2-p)` and `2(1-p)/(2-p)`. This proof retains the asymmetric orientation
of the original Bregman deficit.

The function z -> exp(-z^(2/p)/2) has global Lipschitz constant L_p, where

    L_p^2 = p^(-2)(2-p)^(2-p) exp[-(2-p)].

Apply it to z=(alpha H)^(p/2), use FQ9, and put
G_alpha=exp(-alpha F/2). For 0<alpha<=1 this gives pointwise, for every
receiving mark,

    |G_alpha(z+w)-G_alpha(z)|^2
       <= [e L_p^2/(1-p)] alpha^p
                                    D_p(H(z),H(z+w)).      (FQ10)

Combining FQ8 and FQ10 yields the actual changed-source estimate

    E integral_before_exit Gamma_k(G_alpha) dt
      <= [e L_p^2/(eta(1-p))] alpha^p
                            exp(Xi_*T)(m+pAT).              (FQ11)

Every original receiving mark is included. No contact-only row, clipped
energy or constant reference kernel appears in FQ11.

The unscaled finite-height tail is simultaneously

    P(F(t wedge exit)>M)
       <= exp(Xi_*T)(m+pAT)/(1+M)^p.                         (FQ12)

On a declared native compact with alpha F<=M_*, FQ7 additionally gives
`E[1_live alpha F]<=M_*^(1-p) alpha^p exp(Xi_*T)(m+pAT)`.
Thus a fixed finite quadratic control retains both a genuine unscaled
height resource and near-bit fidelity. The exponent p can be any fixed
number below one; the constants depend on that choice and must not be
treated as uniform when p approaches one.

## 5. A concrete paid large-tail deletion

Take theta=-1 on |w|>L and theta=0 otherwise, with fixed L>0. Let
q_L=sup_z integral_(|w|>L)K(z,dw)<=C Lambda L^(-sigma).
Then Xi_*<=Psi_(p,eta)(-1)q_L, so FQ7--12 apply before the native limit.

There is an even simpler first-moment estimate here. Nonnegativity of F'
implies

    G_(<=L)F = GF-integral_(|w|>L)(F'-F)K
                      <=A+q_L F.

Consequently `E F_stopped<=exp(q_LT)(E F_start+AT)`. This is quantitative
original-source payment, unlike merely preserving an exact zero event
after a likelihood change. The retained bounded marks are still the
actual original even row and have zero full velocity drift under the
symmetric compensated convention. No constant-coefficient replacement
has occurred.

## 6. What this does not prove

FQC allows a specified finite quadratic row control, large-tail deletion,
and useful small odd tilts, with all source costs visible. It does not
allow an arbitrary order-one replacement of all small-mark coefficients:
the quadratic rate of that replacement is generally infinite.

The normal-current route was checked against the archived PSH theorem,
blob `cbaf64d3d6e6802eb2ecc393ba7c44533eaeee07`, and SNC diagnostic,
blob `863d8fbc9ef67d17ea20fec401d84488979db066`. PSH already gives an
affine conditional-velocity hyperplane on a singular spatial occupation
component. SNC shows that normal currents plus positive full-velocity
births and source-base equivalence alone do not exclude that component;
its bounded drift and finite activity are outside the original class.
The original even zero-drift lower jump row still has to enter a new
kinetic trace or same-law communication argument. FQC does not supply it.

The next executable use is a declared control with finite Xi_* that creates
overlap of the SAME actual-calendar-time spatial marginals. Weak proximity
to a smooth reference, total variance, and an unpaid exact-position
conditional covariance do not establish that overlap.
