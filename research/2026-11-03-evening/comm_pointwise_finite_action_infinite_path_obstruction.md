# Pointwise finite action can be infinite along an actual kinetic path

Date: 3 November 2026. Author: `/root/communication`.
Status: written auxiliary construction; independent reconstruction requested.

This tests the exact profile-preserving replacement in
`comm_profile_exact_finite_action_row_replacement.md` (PFRR). It gives one
bounded C-infinity classical profile with bounded forcing for a FIXED
additive original row. Every replacement preserving its first two collision
responses, relative to a prescribed different constant reference, has infinite
path action with uniformly positive probability. There is also a separate
smooth nonflat example that excludes a positive lower-semicontinuous cutoff
through a response-rank degeneration.

Neither profile is irregular. These are obstructions to upgrading a pointwise
finite-action reduction to a path-budget theorem, not counterexamples to the
authoritative Hölder estimate. The reference is prescribed: the ORIGINAL
constant row itself is of course an action-zero alternative reference.

## PFO1. Exact frequency responses

Work in dimension one, fix 0<sigma<2, and put

    nu(dw)=|w|^(-1-sigma)dw,
    A_sigma=integral (1-cos u)|u|^(-1-sigma)du,
    B_sigma=integral (1-cos u)^2|u|^(-1-sigma)du.

Both constants are finite and strictly positive. At small u the respective
integrands are O(|u|^(1-sigma)) and O(|u|^(3-sigma)); at infinity their
bounded numerators are integrable against the stable tail.

Let the original row multiplier be a constant kappa>0 and prescribe a
different constant reference a0>0. At one fixed source, suppose the entire
velocity profile is

    f(v)=A cos(omega v),               A>0, omega>0.

Let khat be any even bounded positive row which preserves both Lf and
L(f^2) at that source, and write q(w)=khat(w)-a0. Define its possibly
infinite discrepancy by `b=integral q^2dnu`.

At theta=omega v the two symmetrized response functions are

    g1(w)=A cos(theta)[cos(omega w)-1],
    g2(w)=(A^2/2)cos(2theta)[cos(2omega w)-1].             (1)

If cos(theta) is nonzero, exact preservation of Lf and Cauchy--Schwarz give

    b >= (kappa-a0)^2 A_sigma^2/B_sigma * omega^sigma.     (2)

The amplitude and phase cancel from the ratio
`(integral g1 dnu)^2/integral g1^2dnu`. If cos(theta)=0, then
cos(2theta)=-1, and g2 gives the same bound with the larger factor
`(2omega)^sigma`. Thus (2) holds at EVERY source velocity. It is automatic
when b is infinite. No velocity distribution or non-atomicity premise is
needed.

Suppose further that |q|<=Q and q=0 on |w|<delta. Since
`|cos(omega w)-1|<=2`, either nonzero response in (1) gives

    delta <= C(sigma,Q,|kappa-a0|) omega^(-1),             (3)

where one permissible constant, using g1, is
`[4Q/(sigma |kappa-a0| A_sigma)]^(1/sigma)`; the g2 case only improves it
by a factor two. This is a necessary upper bound on ANY exact local
additive cutoff, not a feature of one chosen optimizer.

## PFO2. One globally smooth profile with infinitely many required scales

Choose a nonnegative smooth chi supported in (-1,1), equal to one on
[-1/2,1/2]. Choose a small L>0, to be fixed in PFO3, and set for n>=1

    x_n=L 2^(-n),      ell_n=L 2^(-n-4),
    r_n=2^(-n^2),      omega_n=r_n^(-1),
    A_n=2^(-n^4),      chi_n(x)=chi((x-x_n)/ell_n).

The supports of chi_n are pairwise disjoint and lie in (0,L). Define

    f(t,x,v)=sum_(n>=1) A_n chi_n(x) cos(omega_n v).        (4)

The sum has at most one nonzero term at every x. It extends by zero at
x=0 and for x outside these supports. For every pair of derivative orders
j,k,

    ||partial_x^j partial_v^k
             [A_n chi_n(x)cos(omega_n v)]||_infinity
       <=C_j A_n ell_n^(-j) omega_n^k
       =C_j L^(-j)2^(-n^4+jn+4j+kn^2).                  (5)

These quantities decay faster than every power of x_n. Standard derivative
extension by zero, or the difference quotients using (5), therefore makes
f C-infinity in (t,x,v) globally, with every derivative vanishing at x=0.
The same bounds are uniform over all real v. In particular f is bounded
on the target domain D.

With the FIXED original kernel `K=kappa |w|^(-1-sigma)`, the exact forcing is

    h=v partial_x f-L_kappa f,
    L_kappa f=-kappa A_sigma
                   sum_n A_n omega_n^sigma chi_n(x)cos(omega_n v). (6)

Equation (5) and the analogous bounds with an extra omega_n^sigma show
that h is smooth and bounded on Q, where |v|<1. Thus (4),(6) are an actual
bounded classical target solution for one fixed admissible tuple. A common
constant multiplier could normalize `||f||_infinity+||h||_infinity<=1` if
desired; all required-action bounds below are unchanged by that multiplier.

Let

    J_n=[x_n-ell_n/2,x_n+ell_n/2]

be the core of the nth bump. On J_n the profile has the exact single-frequency
form of PFO1. Hence EVERY even row preserving both responses from the original
kappa row satisfies

    b_hat(t,x,v)>=c(sigma,kappa,a0) r_n^(-sigma)
              for every x in J_n and every v,             (7)

and any additive-below-cutoff version satisfies `delta(t,x,v)<=C r_n`.
In particular there is no positive lower-semicontinuous cutoff on a compact
containing the accumulating cores and their limit. Since

    sum_n |J_n| r_n^(-sigma)
       =L sum_n 2^(-n-4+sigma n^2)=infinity,               (8)

the pointwise requirement has a genuinely nonintegrable spatial cost.

PFRR nevertheless constructs a pointwise finite-action replacement for this
profile, with only a once-enlarged ellipticity interval. Thus (7),(8) are
consistent with b_hat finite at each individual source.

## PFO3. A positive-probability actual path sees infinite action

Fix a finite upper multiplier bound Lambda_hat for the candidate replacement
rows. For example, one may take original bounds [1,3], kappa=1, a0=2 and
Lambda_hat=7/2, matching PFRR with epsilon=1/2. Let an already constructed
conservative kinetic law have such an even row, zero symmetric-truncation
drift, no continuous velocity martingale, and X'=V. The row may depend on
the complete retained past. Assume its pointwise row preserves both responses
in (4),(6). No existence or uniqueness of an arbitrary new rough martingale
problem is being inferred; the statement applies to every supplied actual
law with these characteristics. The original additive law is one such law
if its own, possibly infinite, discrepancy from a0 is used.

At a fixed physical time t0=3/4 start at X=-L and V=v0=1/4. Put

    H=4L/v0=16L.

Take L so small that t0+H<1, 5L<1/2, and the structural maximal bound below
has right side at most 1/2. The full original-row upper bound and evenness
give, from every starting history,

    P(sup_(0<=t<=H)|V_(t0+t)-v0|>v0/2)
                  <=C_sigma Lambda_hat H (v0/2)^(-sigma). (9)

For completeness, exclude marks larger than v0/8 at a cost bounded by their
compensator. The remaining symmetrically compensated martingale has expected
square bracket at most `C Lambda_hat H v0^(2-sigma)`; its L2 maximal estimate
gives (9), with a changed C_sigma. No future row is frozen or replaced in
this calculation. It applies after admissible extension outside Q, or before
the true exit; the event below remains strictly in the original interior.

With probability at least 1/2, therefore,

    v0/2<=V<=3v0/2 throughout [t0,t0+H].                    (10)

On this event X is strictly increasing and absolutely continuous, starts
at -L, ends at or beyond L, and stays inside [-L,5L]. It traverses EVERY J_n.
Its speed is at most 3v0/2, so the time spent in each core is at least
`2|J_n|/(3v0)`. Using (7),(8) pathwise gives

    integral_(t0)^(t0+H) b_hat(t,X_t,V_t)dt=+infinity.      (11)

All those core traversals occur with (t,X,V) inside
`(1/2,1) x B_(1/2) x B_(1/2)`. The strict upper velocity in (10) is 3/8.
The conclusion is unchanged by a genuine stop at the boundary of a slightly
larger fixed interior box, because this event does not meet that boundary.

Thus EVERY supplied actual law for a response-preserving row with this fixed
upper bound has probability at least 1/2 of infinite discrepancy action
relative to a0. This rules out a deterministic path budget, finite expected
path budget, or finite-action-almost-sure conclusion from PFRR alone. It is
stronger than merely observing an unbounded coefficient on a compact.

## PFO4. The local cutoff can collapse at a NONFLAT smooth profile

The preceding limit x=0 is velocity-flat. The following modification shows
that excluding all sources with identically zero profile increments does
not restore a positive lower-semicontinuous cutoff.

Use the same smooth bumps and define

    f_tilde(t,x,v)=sin v
       +sum_n A_n chi_n(x)[cos(omega_n v)-1].              (12)

Again this is globally bounded C-infinity, and the forcing
`v partial_x f_tilde-L_kappa f_tilde` is bounded on Q. At every core source
with v=0, the even second difference of sin v is identically zero, whereas
that of the nth perturbation is

    G1(w)=A_n[cos(omega_n w)-1].                           (13)

Therefore preservation of L f_tilde ALONE already forces (2),(3), with
omega=omega_n, at each `(t,x_n,0)`. Its cutoff must tend to zero.

At the limiting source `(t,0,0)`, however, the entire velocity profile is
sin v. It is not constant, and its original jump energy is

    Gamma_kappa(sin)(0)=kappa integral sin^2 w nu(dw)>0.   (14)

For the two-response vector, the first even response vanishes there and
the second does not: the response rank drops to one. The nearby tiny even
mode supplies an independent response direction at arbitrarily fine mark
scales. Thus any strictly positive lower-semicontinuous cutoff would violate
its own liminf inequality at this NONFLAT source. This is a genuine response-
rank phenomenon, not an exterior-value discontinuity: (12) is smooth in all
variables and at every receiving velocity.

This second example proves the compact cutoff obstruction. Its large-action
bound was only asserted at v=0, so PFO3's whole-path conclusion is not claimed
for (12). The first example supplies that separate conclusion.

## PFO5. What an amplitude weight can and cannot do

For the first profile on a core, the original energy is exactly

    Gamma_kappa f
       =kappa A_n^2 omega_n^sigma
           [B_sigma cos^2(theta)+C_sigma sin^2(theta)],
    C_sigma=integral sin^2 u |u|^(-1-sigma)du>0.            (15)

Thus it is comparable to `A_n^2 r_n^(-sigma)` uniformly in v. Unlike the
unweighted action lower bound, this weighted quantity has a summable integral
and in fact a bounded smooth pointwise realization, by A_n's rapid decay.

There is also a response-preserving replacement with action at most
`C r_n^(-sigma)` on each bump in PFRR's midpoint-reference setting. For this
construction and PFO6 fix, concretely, original bounds [1,3], kappa=1,
a0=2 and output bounds [1/2,7/2]. The prescribed-reference lower bounds
PFO1--PFO4 remain valid for arbitrary distinct positive kappa,a0. Apply
PFRR1 ONCE to the fixed two-dimensional
response `[cos u-1,cos(2u)-1]`, with original correction kappa-a0 and fixed
contrast slack 3/2. Its finite-cutoff correction q_*(u) matches both responses.
Use `q_n(w)=q_*(omega_n w)` on the nth x-support and zero elsewhere. Scaling
preserves both identities for f and f^2 at every phase, including vanishing
cosine factors. Its action is `B_* omega_n^sigma` for the one finite number
`B_*=integral q_*^2 nu`. Hence in this example the squared local amplitude
times the least action is comparable to the original energy.

This explains why profile energy can remain tiny while reference likelihood
cost explodes. It does not make an amplitude-weighted action sufficient for
phase-law overlap: the likelihood criteria pay the unweighted action, and
the weight vanishes precisely in the tiny-amplitude regions of this example.
No universal weighted-action theorem is asserted. The nonflat rank-loss
example further shows that a nonzero ambient profile energy alone does not
prevent collapse of the exact response cutoff.

## PFO6. An actual realization of the pointwise finite-action replacement

The explicit scaled q_* construction in PFO5 defines a deterministic Borel
row k_hat(x,w), with the concrete midpoint-reference parameters fixed there,
independent of the source velocity and physical time. It has
the stated fixed lower and upper bounds, is even, and has finite discrepancy
at EVERY source, including x=0 where q=0. Its actual kinetic realization can
be constructed directly on the positive-velocity crossing used above. Thus
the infinite-path-action phenomenon is not only conditional on existence of
a new rough law.

Use position itself as a temporary clock. Write its deterministic parameter
as q in [0,2L], set x(q)=-L+q, and seek a velocity W_q in
`[v0/2,3v0/2]` whose q-clock jump intensity is

    [k_hat(x(q),w)/W_(q-)] |w|^(-1-sigma)dw dq.           (16)

Here q is the space-clock variable; it is unrelated to the correction
function q_*(w) in PFO5. For each x define the strictly decreasing continuous
positive-mark tail

    H_x(r)=integral_r^infinity k_hat(x,w)w^(-1-sigma)dw.

Its bounds are
`lambda_hat r^(-sigma)/sigma<=H_x(r)<=Lambda_hat r^(-sigma)/sigma`.
For z>0 define F_(x,v)(z)>0 by

    H_x(F_(x,v)(z))=v z^(-sigma)/sigma,

and extend oddly to z<0. Positive-tail matching proves that this map sends
the reference stable measure nu(dz) to `[k_hat(x,w)/v]nu(dw)` exactly.
For v in any fixed compact positive interval its bounds and the lower
bound on k_hat imply

    |F_(x,v)(z)|<=C|z|,
    |F_(x,v)(z)-F_(x,v')(z)|<=C|v-v'||z|.                 (17)

One may obtain the second inequality by implicit differentiation at almost
every tail radius and integration in v. The tail is locally absolutely
continuous with derivative bounded away from zero in magnitude on every
compact radius interval; its inverse is therefore locally absolutely
continuous. Its derivative is bounded by C|z| uniformly using the first
tail comparison. These facts require no derivative or continuity of k_hat
in x or w. Measurability follows by inverse distribution functions.

Clamp v to a fixed larger positive interval in the coefficient before
constructing the process. A compensated Poisson integral of F_(x(q),v)(z)
over |z|<=1 has a uniform L2-Lipschitz bound in v, since
`integral_(|z|<=1)|z|^2nu(dz)<infinity`. Picard iteration constructs its
adapted solution. Marks |z|>1 have finite rate and are interlaced. Stop at
the first exit of W from [v0/2,3v0/2]. The clamp has not changed the
coefficient before that stop. Oddness makes every change of symmetric
truncation contribute zero drift. This gives exactly (16) through the stop,
with no continuous martingale part, even though infinitely many x-bump
regions accumulate at q=L.

Define the strictly increasing physical clock and its inverse by

    t(q)=t0+integral_0^q (1/W_r)dr,       q=q(t),
    X_t=-L+q(t),                         V_t=W_(q(t)).

Before the genuine velocity stop, dq=V_t dt, so (16) becomes the exact
physical compensator `k_hat(X_t,w)nu(dw)dt`, and X'=V. Any bounded-time
or spatial exit faces are retained. This is a stopped actual realization;
no arbitrary continuation after its interior velocity exit is identified
with the same response-preserving row. No conclusion below uses a
post-stop portion.

In the q-clock the intensity is at most `2Lambda_hat/v0` times nu. The
same elementary maximal estimate as (9), now over q-length 2L, shows that
the full crossing occurs without velocity exit with probability at least
1/2 after reducing L once. On this event its physical duration is at most
`4L/v0=H`, and every core is traversed. Formula (11) therefore holds for
this EXPLICIT actual stopped realization of a row whose discrepancy is
finite at every individual source. Its path action is infinite with
positive probability, and its expected path action is infinite as well.

The construction is a proof of local existence for this one position-only
replacement. It is not an existence theorem for every measurable
profile-selected row in PFRR. No new row is silently substituted inside a
law that was previously fixed.

## Remaining question

A successful profile-sensitive comparison must discard or cancel invisible
small-amplitude responses before paying full path likelihood, while retaining
the normalized two-anchor payoff and every physical source/exit face. Exact
preservation of f and f^2, even for one exceptionally smooth profile with
bounded forcing, is not enough to supply a uniform reference-action budget.
The original constant row remains a perfect alternative reference in this
calibration, so the possibility of a different profile-adapted reference for
the full target is not excluded.
