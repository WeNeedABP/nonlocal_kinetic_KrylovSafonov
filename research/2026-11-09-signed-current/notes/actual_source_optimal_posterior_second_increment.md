# The optimal copied posterior does not erase the actual-source second increment

Date: 2026-11-09 UTC. Author: `/root/receiving_trace`.
Abbreviation: PSO.
Status: **written own-posterior kinetic obstruction; independent audit requested**.

PSR left open whether choosing the CURRENT optimal copied posterior,
rather than an arbitrary smooth output estimator, removes its surviving
second resolvent action. The answer is negative for the general actual
source class. This note gives the exact limiting action and its sign.

The construction uses a smooth genuine kinetic row, one actual first
product source, the original immutable tag, the genuine correlated
kinetic copy, exact physical time, and the complete true cap. It does
not supply the native folded field or a fixed-horizon native budget
tending to zero. Therefore it is not a counterexample to the target,
and it does not exclude a cancellation using that additional structure.

## 1. Exact family and statement

Fix `d=1` and `1<sigma<2`. Keep PSR's positive smooth nonconstant
periodic q, the actual rows and resonant mean ages

    q_e(v,w)=q(v/e),
    G_e=partial_t+v partial_x+q(v/e)L_nu,
    h=h_e=e^sigma/c_sigma,
    L_nu exp(i xi v)=-c_sigma|xi|^sigma exp(i xi v).  (PSO1)

All ellipticity constants and full tails are fixed. The velocity law
is independent of position and of the tag. Start with equal tag masses
at `(X_0,V_0)=(-a_x,0)` and `(a_x,0)`, for a fixed `a_x>0`.
The tag is this ORIGINAL initial choice.

Use a fixed even smooth COMPACT velocity probability r and a smooth
compact incoming multiplier kappa so that

    JF(x,v)=kappa(v)int r(v')F(x,v')dv'

is a genuine dominated source for every e. Mark the original jumps.
Let S be its first event after 0, and use the birth strip `[0,b]`,
where b is fixed and sufficiently small. Its exact colored birth is

    B_(e,i)(dt,dx,dv)=1_(0<t<b)dt m_(e,t,i)(dx)r(v)dv.
                                                               (PSO2)

The first-source survival is retained. As in PSR4, the uncolored
birth mass per time is at least one fixed `m_*>0`. The source does
not inspect the receiving velocity beyond its prescribed density r.
Fix a terminal time `T>b` and retain the true terminal phase.

Let C be TFV's observation at one FIXED positive age tau_*, with its
fixed Student velocity factor; the pure genuine kinetic copy works
as well. It observes exact physical time. Define complete measures

    mu_e=B_e R_h^T,       nu_e=B_e(R_h^T)^2,
    Theta_e=nu_e-2mu_e+B_e,
    P_e=mu_e C,
    u_e=d(P_e)_1/dP_e.                                (PSO3)

Thus u_e is the CURRENT optimal copied posterior of the actual
exponential-age population, on its own prior. It is not a fitted
posterior of the birth or gamma-two prior.

Put `P_B=B_e C` and let beta_B be its ordinary copied birth posterior.
For a finite tagged observed phase measure P define

    D_nu(P)=int P(do)int nu(dw)
                 |beta_P(o+(0,w))-beta_P(o)|^2.       (PSO4)

When physical time is present it is retained and integrated in this
definition. Let u and H be PSR's PERIODIC functions

    R=(Id-q A)^(-1),  A exp(i n y)=-|n|^sigma exp(i n y),
    u=R q,       H=(R-Id)R q,
    bar H=mean(H)=mean(u A u)<0.                     (PSO5)

There is a fixed positive gamma, depending only on the copy/moment
exponents, such that

    -sum_i int (i-u_e(o))^2 d(Theta_(e,i) C)(o)/h
       =-bar H D_nu(P_B)+O(h^gamma+h^(1/sigma))
                  +O(h^(-2)e^(-(T-b)/h)).           (PSO6)

All constants are uniform in e. For b sufficiently small but FIXED,

    D_nu(P_B)>=c_*>0.                               (PSO7)

Therefore the left side of PSO6 has a strictly positive lower limit.
This is exactly the sign of the remaining second-prior action in
MRA's source-minus-scale-derivative identity.

## 2. A uniform two-scale resolvent expansion on copied tests

First consider the actual VELOCITY resolvent R_h on the whole line.
Let F be bounded with bounded derivatives through order four. Write
`a=L_nu F`, `u_e(v)=u(v/e)`, and `g=R u`. The exact generator scale
in PSO1 gives

    R_h F=F+h u_e a+O(h e+h^2),
    R_h^2F=F+h(u+g)(v/e)a+O(h e+h^2),                (PSO8)

in sup norm, with a constant controlled by those test norms.
Here is a direct proof which avoids an unproved homogenization
statement about the prebirth law.

For any fixed smooth periodic f and bounded smooth a,

    L_nu[f(v/e)a(v)]
       =c_sigma e^(-sigma)(A f)(v/e)a(v)+E_e(v),
    ||E_e||_infinity<=C(1+e^(1-sigma)).             (PSO9)

Indeed the product commutator is bounded by

    C int min(|w|/e,1)min(|w|,1)nu(dw),

plus `||f||_infinity ||L_nu a||_infinity`. For `1<sigma<2`, the
displayed integral is `O(1+e^(1-sigma))`. This estimate retains
every large mark.

Apply `Id-h q_e L_nu` to `F+h u_e L_nu F`. Its leading terms
cancel because `u-q A u=q`. Its residual is
`O(h^2(1+e^(1-sigma)))=O(h e+h^2)`. The actual resolvent is a
sup-norm contraction, so this proves the first expansion. Similarly,

    R_h[u_e a]=g(v/e)a+O(e+h)

because `g-q A g=u`. Apply R_h once more to obtain the second line
of PSO8. The periodic correctors are fixed smooth functions; no
derivative of q_e is estimated uniformly.

For a smooth compact receiver r, periodic averaging has a uniform
first-order error:

    int r(v)[f(v/e)-bar f]a(v)dv=O(e).

To see this, use the bounded periodic primitive of `f-bar f` and
integrate by parts once against `r a`. Thus PSO8, averaged over the
TRUE product receiver and followed by the fixed copy, gives in total
variation of the observed phase

    r(R_h-Id)C=h bar u (L_nu^*r)C+O_TV(h e+h^2),
    r(R_h^2-Id)C=h(bar u+bar g)(L_nu^*r)C
                                      +O_TV(h e+h^2). (PSO10)

The total-variation assertion is justified by duality: a bounded
output test psi gives `F=C psi`, whose phase derivatives through
order four are bounded by the fixed copy's L1 derivative norms.
The estimates above are uniform over `||psi||_infinity<=1`.
Spatial translates of that test do not change the constants.

In particular the difference of the coefficients in PSO10 is exactly
`bar g-bar u=bar H`. The identity PSR6 gives its strict negative sign.

## 3. Restoring actual transport and exact birth time

Let `P_u^e` be the full actual kinetic continuation, `V_u^e` its
velocity semigroup, and `E_u(x,v)=(x+uv,v)` free flight. Free flight
below is an ANALYTIC comparison, not a replacement physical law.

The stable upper bound and increment evenness give, uniformly in
the initial velocity,

    E|V_u-V_0|<=C u^(1/sigma).

For example integrate the uniform tail estimate obtained by the
large-jump/small-martingale split. It is here that `sigma>1` is used.
Consequently the actual position differs in mean from `x+u v` by
at most `C u^(1+1/sigma)`. The fixed copy's spatial L1 derivative
converts this to the same total-variation error after copying.

The residual velocity-collision difference can then be moved from
spatial position `x+uv` to x with error `O(u^2)`: integrate once in
the spatial displacement, use bounded birth velocity, and apply
velocity Dynkin to the copied spatial derivative. Its full even
collision generator has bounded L1 norm uniformly in e. Hence

    (m_s r)P_u^e C-(m_s r)E_u C
      =m_s[r V_u^e-r]C
                  +O_TV(u^(1+1/sigma)+u^2).         (PSO11)

This holds separately for the original colors and uniformly for
their finite birth spatial measures.

Next restore the actual birth-time variable. Put

    K_(e,u)(x,o)=int [r V_u^e-r](dv)k_(tau_*)(o-(x,v)).

Dynkin and the full row bound give

    ||K_(e,u)(x,.)||_1+||partial_x K_(e,u)(x,.)||_1
                                                <=C u.       (PSO12)

SCW's exact killed-source identity applies to the test
`kappa(v)K_(e,u)(x,o)`. Its velocity dependence in the incoming
state is ONLY kappa. In particular the derivative terms are
`v kappa partial_x K`, `(L_q kappa)K`, and `-kappa bar kappa K`.
Together with PSO12 they give

    ||(m_t-m_s)K_(e,u)||_1<=C u|t-s|.               (PSO13)

This is colorwise source-time regularity on the ACTUAL prebirth law.
It is not a derivative of the physical row or of its continuation.

For arrivals at `t=s+u`, replace `m_(t-u)` by `m_t` in this collision
difference. PSO13 costs `O(u^2)` on the common birth strip. At either
support edge the time interval has width at most u, while PSO12 has
size `O(u)`, again giving `O(u^2)`. Thus neither birth edge has a
first-order unrecorded error.

Average with the exponential and gamma-two age densities and use
PSO10--11. With `R_h^0` denoting the complete FREE-FLIGHT comparison
resolvent, one obtains on the full observed space-time space

    B_e(R_h^T)^j C-B_e(R_h^0)^j C
       =h c_j L_nu(P_B)+O_TV(h^(1+1/sigma)+h^2)
                    +O_TV((1+T/h)e^(-(T-b)/h)),
    c_1=bar u,       c_2=bar u+bar g.               (PSO14)

The cap error bounds the TRUE actual and true free-flight endpoint
measures separately. It does not identify their phases or erase
either terminal record. Equivalently prove PSO14 first on the
uncapped extensions, then use the exact exponential/gamma tail
beyond the fixed gap `T-b`.

Subtract twice the j=1 line from the j=2 line. If
`Theta_e^0=B_e(R_h^0-Id)^2`, then

    Theta_e C=Theta_e^0 C+h bar H L_nu(P_B)
                 +O_TV(h^(1+1/sigma)+h^2)
                 +O_TV((1+T/h)e^(-(T-b)/h)).        (PSO15)

This is a full observed-measure comparison, so it can be paired
with a bounded loss that is only Borel in physical time.

## 4. QSR pays replacement by the current OPTIMAL posterior

Extend beta_B outside its birth strip by its copied endpoint trace
at b; the choice at the cap is irrelevant up to its displayed
exponential mass. Call the resulting bounded function beta_*.
QSR applies uniformly to the present fixed compact source and copy:
the row bounds, moments, copied birth mass lower bound, and all
source-time norms are uniform in e. In particular, for some gamma>0,

    int P_B|u_e-beta_*|^2=O(h^(1+gamma)),
    int mu_e C|u_e-beta_*|^2=O(h^(1+gamma)),
    int nu_e C|u_e-beta_*|^2=O(h^(1+gamma)),
    int nu_e C|beta_(nu_e C)-beta_*|^2=O(h^(1+gamma)),
                                                               (PSO16)

with exponential cap errors understood.

For precision, QSR's reference-weighted proof also gives its
OWN-weighted form. If `p_i=q_i+epsilon d_i`, the identity

    p(u-beta)=(p_1-q_1)-beta(p-q)

bounds the outer weighted square by `C epsilon L^(-beta_moment)`.
On the inner ball, the polynomial lower bound on q and the uniform
sup error make `p<=2q`, giving `C epsilon^2 L^m`. Optimizing L
gives the same `epsilon^(1+gamma)` bound. The nu-weighted bound
for u_e follows also from the scale-refit square and the ordinary
nu posterior bound. The initial-age scalar normalization and the
postbirth/cap edges are exactly those of QSR.

These are squares, so posterior optimality gives the needed strong
replacement inside the SIGNED second increment. Write `u=u_e`,
`beta=beta_*`, and `v=beta_(nu_e C)`. Pointwise conditional loss
identities give

    mu_e C[(I-u)^2-(I-beta)^2]
                           =-int mu_e C|u-beta|^2,
    P_B[(I-u)^2-(I-beta)^2]=int P_B|u-beta|^2,
    nu_e C[(I-u)^2-(I-beta)^2]
      =int nu_e C[(u-beta)^2-2(v-beta)(u-beta)].

PSO16 and Cauchy--Schwarz therefore imply

    sum_i int[(i-u_e)^2-(i-beta_*)^2]
                              d(Theta_(e,i)C)
                                     =O(h^(1+gamma)). (PSO17)

No first-order linear posterior error divided by h has been hidden.
This is the place where using the CURRENT optimal posterior matters.

## 5. The free-flight second loss is smaller than first order

For a fixed deterministic age u, let `F_u=B_e E_u C`, with exact
arrival time `s+u`. The phase part is free flight of the actual
product birth; the original birth time s is recovered from the
observed arrival time and the fixed u.

The deterministic-age counterpart of QSR gives

    J_u=int F_u|beta_(F_u)-beta_*|^2<=C u^(1+gamma)
                                                               (PSO18)

for small u. Indeed copied birth-time and ballistic motion differ
by `O(u)` in the weighted L1 and sup norms; the same polynomial
posterior interpolation applies. The shifted postbirth support edge
has width u and is compared with the actual endpoint birth trace.
There is no fictitious posterior on a missing initial-time fiber.
For larger u a bounded-mass estimate suffices under the exponential
age tail.

The function `r_0(u)=Risk(F_u)` has a UNIFORM bounded second
derivative near zero. To verify this without differentiating a
physical law, change the time variable from arrival `s+u` to birth
s. For each s, differentiating its copied density in u places
`-v partial_x` and `v^2 partial_x^2` on the fixed copy. Birth
velocities are bounded and the copy has global relative spatial
derivatives, so these two derivatives of each color density are
bounded in absolute value by a fixed constant times that density.
Twice differentiating the quadratic perspective thus gives
`|r_0''(u)|<=C B_e(total)`, uniformly in e.

The signed age law for `(R_h^0-Id)^2` has total mass zero and first
moment zero. Its action on r_0 is therefore `O(h^2)`. By the exact
projection identity, its action on the loss `(I-beta_*)^2` differs
only by its action on J_u, which is `O(h^(1+gamma))` by PSO18.
Retaining the same true-cap tail yields

    sum_i int(i-beta_*)^2 d(Theta_(e,i)^0 C)
       =O(h^(1+gamma)+h^2)
                    +O((1+T/h)e^(-(T-b)/h)).        (PSO19)

This argument does not assume a time derivative of beta_*.

## 6. Exact collision sign at the copied birth posterior

For the common constant collision generator, the optimal-posterior
identity is

    sum_i int(i-beta_B)^2 L_nu(P_B)_i=D_nu(P_B).     (PSO20)

It follows by moving the symmetric generator to the loss and
conditioning the original tag on the incoming observed phase. The
linear error has zero conditional mean, leaving precisely the
nonnegative square in PSO4. Positive-copy scores justify the small
marks; bounded losses and the stable tail justify the full large
marks. All physical times remain separate in this calculation.

The measure `L_nu(P_B)` is supported on the real birth strip, where
beta_*=beta_B. Pair PSO15 with its bounded loss, use PSO19--20, and
then use PSO17. This proves PSO6 with the exact negative mean bar H.

## 7. The copied birth has a uniform strictly positive velocity dissipation

It remains to verify PSO7 for ACTUAL first births. Start with the
ideal pair of spatial atoms `+/-a_x`, the same compact receiver r,
and the chosen genuine copy. Write

    K=(vertical r)*k_(tau_*),
    P_1^*(x,v)=K(x-a_x,v)/2,
    P_0^*(x,v)=K(x+a_x,v)/2.                         (PSO21)

Its posterior is not a function of x alone. Here is a direct check
which does not appeal to a Gaussian proxy. Let `(X_c,V_c)` have
density K. It has finite first moments because `sigma>1`. If the
posterior in PSO21 were independent of v, the conditional velocity
law of K at spatial x would be `2a_x`-periodic in x. Its conditional
mean would then be periodic and bounded. The mean is continuous:
the fixed copy's relative spatial score gives local domination of
the first velocity-moment integral, and its spatial marginal is
strictly positive.

That boundedness is impossible. The joint characteristic function
of K is

    rhat(eta) exp[-A_0 c_sigma int_0^(tau_*)|eta-s xi|^sigma ds]
                                   rhat_H(eta-tau_*xi).

The compact even receiver has zero first derivative at zero. Direct
differentiation in eta at zero, together with the Student tail
asymptotic, gives

    E[V_c exp(i xi X_c)]
       =-i C_* sign(xi)|xi|^(sigma-1)
                              +o(|xi|^(sigma-1)),
    C_*>0.                                          (PSO22)

The stable-copy contribution to C_* is already
`A_0 c_sigma tau_*^sigma>0`; the fixed oblique Student contributes
another nonnegative, in fact positive, coefficient. Its derivative
asymptotic follows by scaling `int v sin(xi v)r_H(v)dv`, using the
strictly positive stable-order tail. With no oblique factor, the
stable contribution alone gives the same contradiction.

If `E[V_c|X_c]` were bounded, finite `E|X_c|` would instead imply
`|E[V_c(exp(i xi X_c)-1)]|<=C|xi|`. Since `1<sigma<2`, this
contradicts PSO22. Thus the posterior genuinely varies in v.
Its continuous positive densities then imply
`D_nu(P^*)>0`; one compact output set and one bounded nonzero-mark
annulus already have a strictly positive contribution.

Return to the actual first births. Translation invariance in x and
the common velocity/source law give

    m_(e,t,1)=one_half n_(e,t)(.-a_x),
    m_(e,t,0)=one_half n_(e,t)(.+a_x).

Their total masses agree exactly. The stable upper estimate gives
`E|X_t-X_0|<=C t^(1+1/sigma)`. After weighting by the bounded
incoming kappa and dividing by the lower birth mass m_*, the
normalized spatial source measure is within
`C b^(1+1/sigma)` of the point mass at its own initial x in first
transport distance, uniformly in e and `0<t<b`.

The copied colored densities and their velocity derivatives therefore
approach those in PSO21 uniformly on each fixed output compact as
b is made small, uniformly in e. Choose b once so the positive
compact output/mark contribution just found remains positive.
Multiply by the actual birth mass, bounded below by m_*, and
integrate the fixed birth strip. This proves PSO7.

## 8. What this rules out, and what remains possible

PSO6--7 rule out a uniform `o(1)` bound for the signed MRA action

    -B(R_h^T-Id)^2 C(current optimal copied loss)/h

from actual-source structure, copied source-time regularity, and
posterior optimality alone. Unlike PSR's initial generic-test
statement, the loss here is fitted on the current actual exponential
arrival prior. Both the favorable birth and scale refit squares
are smaller than first order; they do not remove this term.

The original tag, full actual row, physical time, all source support
edges, and the complete terminal face have been retained throughout.
The family does NOT have a supplied common native folded field or a
fixed-horizon native risk budget tending to zero. In particular PSO
does not defeat an argument using that field's constitutive relation,
raw curvature/transport budget, or other genuinely native information.
Those additional premises remain the concrete route left open.

Frozen inputs:

- PSR, `periodic_actual_source_second_resolvent_test.md`,
  `8f917f560f1fcf41b868c7738746a5b7e46fce31`.
- QSR v2, `quantitative_copied_source_refit_from_time_regular_birth.md`,
  `021ee2f2971ff65903a2f6c544bf7c9f722fa710`.
- SCW, `actual_source_commutator_and_copied_birth_time_regularity.md`,
  `6cb0c6842ea7db8081ee4385c8851b937975a7bb`.
- MRA, `changing_mean_age_copied_resolvent_and_prior_commutator.md`,
  `2e6bf3bf6cf8aa7730627a47fee37f1771f4f072`.
- TFV, `transported_fixed_velocity_observation_and_native_fine_face.md`,
  `68c81526cb857e6d7cbc8a123e24260e9ea595f0`.
