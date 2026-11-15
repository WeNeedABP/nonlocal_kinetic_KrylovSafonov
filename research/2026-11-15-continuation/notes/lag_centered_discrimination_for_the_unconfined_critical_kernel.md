# Centered discrimination for the unconfined critical kernel

Date: 2026-11-15 UTC. Author: /root/lag_flux.
Abbreviation: **NCD**, version 1.
Status: new finite centered functional, exact source/current identities,
and calibrated interface limitations; independent audit requested.
No complete target resolution is claimed.

Removing IRA's terminal k makes ordinary Brier risk infinite. One can
instead center the colored density by the ORIGINAL parent color mean.
The resulting nonnegative discrimination energy is finite under a
logarithmic position moment. KCO makes its age evolution contractive.
The complete calculation also shows what is lost: its source test is
signed, and its fine value generally grows rather than tending to zero.

## 1. Infinite common mass, finite signed difference

Let mu(dS,dI) be a nonzero finite measure on R^d times {0,1}, with

    m=mu(1),       c=mu(I)/m,
    int log(2+|S|)dmu<infinity.                       (NCD1)

At one reference age a>0 set

    K_a=int_a^infinity p_t dt/t,       ell=a^(1/sigma),
    p(F)=int K_a(F-S)dmu,
    n(F)=int I K_a(F-S)dmu,
    delta(F)=n(F)-c p(F),       u(F)=n(F)/p(F).

K_a is the complete isotropic stable critical kernel of IRA/RKP.
It is bounded at a positive age, and p is strictly positive and
finite everywhere. Both p and n have infinite total output mass
when their respective parent masses are positive. They are not
probability densities. Define instead

    D_a(mu)=int delta(F)^2/p(F)dF
           =int p(F)(u(F)-c)^2dF.                    (NCD2)

All subsequent integrals use these actual unnormalized quantities.
No infinite risk is subtracted formally in (NCD2).

### Shift estimates for the critical kernel

RKP1 gives K_a(x) asymp (ell+|x|)^(-d) and first two derivative
bounds of the corresponding orders. Consequently, for all h,

    L_a(h):=int |K_a(x-h)-K_a(x)|dx
               <=C log(1+|h|/ell),

    T_a(h):=int [K_a(x-h)-K_a(x)]^2
                          /[K_a(x-h)+K_a(x)]dx
               <=C log(1+|h|^2/ell^2).              (NCD3)

For |h|<=ell, use the first derivative and the comparable
denominators along the segment: the L1 integral is C|h|/ell,
and the squared ratio integrates to C|h|^2/ell^2. For |h|>ell,
split a ball containing both centers, of radius 3|h|, from its
complement. On the ball, bound by K_a(x-h)+K_a(x), whose integral
is O(1+log(|h|/ell)). Outside the ball, the mean-value bound is
C|h||x|^(-d-1), and the denominator is comparable to |x|^(-d).
The resulting L1 and squared-ratio tails are bounded by constants.
These estimates give (NCD3), including both small- and large-shift
ranges and every receiving tail.

Also

    int [K_a(x-h)-K_a(x)]dx=0.                       (NCD4)

Indeed the difference is absolutely integrable by (NCD3). Integrate
over an expanding ball; the difference of its two translated
boundaries is O(|h|/R) at radius R, which tends to zero.

Since int(I-c)dmu=0,

    delta(F)=int (I-c)[K_a(F-S)-K_a(F)]dmu.

Equations (NCD1), (NCD3), and positive domination prove

    delta in L1(R^d),              int delta=0.      (NCD5)

The latter is an ordinary absolutely convergent signed integral,
not a difference of two infinite masses.

## 2. A finite pair bound for centered discrimination

Take two independent copies (S,I),(S',I') under the finite measure
mu. Direct expansion gives

    delta(F)=(1/(2m))int int
            (I-I')[K_a(F-S)-K_a(F-S')]dmu dmu',
    p(F)=(1/(2m))int int
            [K_a(F-S)+K_a(F-S')]dmu dmu'.

Cauchy-Schwarz with this SAME positive pair measure yields

    D_a(mu)<= (1/(2m))int int (I-I')^2 T_a(S-S')dmu dmu'
       <=C int log(1+2|S|/ell)dmu<infinity.          (NCD6)

In the second inequality use
1+|S-S'|/ell<=(1+|S|/ell)(1+|S'|/ell), with a harmless constant
adjustment at the squared-log version. No density or bounded
support of the parent is needed. The bound is homogeneous in mu,
so it introduces no artificial small-mass denominator in the final
estimate.

## 3. Exact age contraction and the same-posterior lower face

Hold mu and c fixed. KCO1 gives p_b=Q_(a,b)*p_a and
delta_b=Q_(a,b)*delta_a. Pointwise Cauchy-Schwarz and positive
Fubini therefore prove

    D_b(mu)<=D_a(mu),               0<a<b.            (NCD7)

This data processing is valid despite the infinite mass of p_a,
because the integrand delta_a^2/p_a is integrable. The common
probability channel is genuinely on the observed output F.

Define the finite face loss using the SAME mixture posterior u_a,

    B_a(mu)=int dmu int p_a(F-S)(I-u_a(F))^2dF,
    V(mu)=m c(1-c).

The exact derivative is

    a partial_a D_a=B_a(mu)-V(mu).                   (NCD8)

To check it, differentiate all colored moments and the perspective
delta^2/p. Since partial_a K_a=-p_a/a, the complete test is

    Xi_c(I,u)=2(u-c)(I-c)-(u-c)^2
             =(I-c)^2-(I-u)^2.                      (NCD9)

The p_a face has total mass one for each parent; hence the first
square integrates to V(mu). The second is precisely B_a, with
no replacement by the face's own posterior. This proves (NCD8).
The test is bounded, so finite positive age intervals permit
differentiation by the full stable-density derivative and cutoff
passage; no separated infinite term is differentiated.

Combining (NCD7)--(NCD8) gives the positive inequality

    0<=B_a(mu)<=V(mu).                               (NCD10)

The upper bound is a consequence of KCO's full convolution order;
it is not the ordinary optimality inequality for a different
posterior. Moreover (NCD6), dominated convergence, and (NCD3)
show D_a(mu)->0 as a->infinity. Thus the complete age budget is

    int_(a_0)^infinity [V(mu)-B_a(mu)]da/a=D_(a_0)(mu).
                                                               (NCD11)

This is a positive fixed-prior theorem. It does not differentiate
the actual physical law or any mark-dependent coefficient.

## 4. Changing the parent: the center derivative cancels exactly

Let beta(dS,dI) be another finite positive measure with a logarithmic
moment, and let mu_h=mu+h beta for h>=0. Its original parent mean
c_h is allowed to change. The exact source-direction derivative is

    d/dh D_a(mu_h)
      =int beta(dS,dI)int K_a(F-S)
                         Xi_(c_h)(I,u_h(F))dF.       (NCD12)

In particular this is not merely the source's squared loss. The
explicit derivative of c_h would contribute
-2c_h' int delta_h, which is ZERO by (NCD5). This cancellation is
legitimate because delta_h is in L1; it does not set an undefined
infinite mean to zero.

Here is a full-tail integrability check for (NCD12). For any fixed
reference center s, put r_z(F)=K_a(F-S)/K_a(F-s), and take expectation
under mu/m. Its mean is P=p(F)/(m K_a(F-s)). Since E(I-c)=0,

    u-c=E[(I-c)(r_z-1)]/P.

If P>=1/2, its absolute value is at most 2E|r_z-1|. If P<1/2,
the bound |u-c|<=1 and E|r_z-1|>=1-P>1/2 give the same inequality.
Thus

    K_a(F-s)|u-c|
       <=(2/m)int |K_a(F-S)-K_a(F-s)|dmu.            (NCD13)

Since |Xi_c(I,u)|<=3|u-c|, integrating (NCD13) first in F and then
in beta bounds the absolute source integral by

    (6/m)int beta(ds,dI')int mu(dS,dI)L_a(S-s)<infinity.
                                                               (NCD14)

For h in [0,1], replace mu_h on the right by mu+beta and its
denominator by m to obtain an integrable pointwise dominator.
The same shift estimate dominates delta_h and the center derivative.
This justifies differentiation of the full-tail functional and
proves (NCD12) without a compact-support or uniform-density premise.

At mu=0 the center is undefined, so set D_a(0)=0. Positive
homogeneity gives the right directional derivative D_a(beta).

## 5. The source test has neither a universal sign nor a positive floor

There are two distinct, exact limitations.

First, the source derivative (NCD12) is genuinely signed. Take a
nontrivial symmetric two-color compact prior with c=1/2. Adding a
copy of that same prior gives derivative D_a(mu)>0 by homogeneity.
Instead add a source with the SAME center s for both colors and
equal color weights. Its source conditional mean is c, so its
averaged test is exactly -(u-c)^2; the derivative is strictly
negative when the current posterior is nonconstant. These examples
are finite auxiliary priors, not native kinetic counterexamples.

Second, the positive compact source masses used to prove IRA's
Brier source floor do not give a positive centered-discrimination
floor. Fix a>0 and take

    beta_delta=(1/2)delta_(-delta e,0)
                    +(1/2)delta_(delta e,1).

Then m=1,c=1/2 and exactly

    D_a(beta_delta)=T_a(2delta e)/8
       <=C delta^2/a^(2/sigma)->0.                  (NCD15)

Both compact color masses stay equal to one half and their spatial
supports are disjoint for every delta>0. Convolution by any common
probability receiver only decreases this energy, by the same
Cauchy-Schwarz argument as (NCD7). Thus the example can retain the
genuine common product velocity density r_0, its fixed endpoint-g
tilt, and an independent Gaussian floor on a buffered lag strip:
the resulting common convolution still satisfies (NCD15), up to
its fixed mass and scale constants.

This disproves only an inference from positive compact source
masses to a uniform positive NCD source value. It does not assert
that the example supplies the complete native low-work continuation
or a target-admissible classical solution. Extra native source
structure could still matter and would have to be proved.

## 6. Native logarithmic moments are sufficient for finiteness

For the actual endpoint-g original population, take

    S=X+tau V+epsilon Z,
    dmu=g(V)dM_t gamma(dZ),
    a_spatial=A tau^(sigma+1).

The only extra condition needed for (NCD1) is a logarithmic X moment:
g(V)log(2+|V|) is bounded for the native Student g, and the Gaussian
has every logarithmic moment. This statement concerns the ordinary
endpoint-g population, not arbitrary future-cost or recent-source
reweightings.

There is a direct uniform sufficient check for the original bounded-
row product-source continuation used in IRA/JBP. Assume the retained
first-source positions lie in a fixed compact set, the velocity
receiver is r_0(v)=c< v >^(-d-sigma), and the original continuation
has the full increment-even row q<=Lambda on a bounded time horizon.
For any 0<p<min(1,sigma), its semimartingale decomposition is

    V_t=V_s+M_t^(small)+J_t^(large),

with zero canonical small drift by increment evenness. The small
martingale has uniformly bounded expected quadratic variation,
because int_(|w|<=1)|w|^2 nu(dw)<infinity. Doob's inequality and
the elementary moment comparison therefore bound its p-th maximal
moment. For the finite-rate large jumps, p<=1 gives

    E sup |J^(large)|^p
       <=E sum_(large jumps)|Delta V|^p
       <=C int_(|w|>1)|w|^p nu(dw)<infinity.

The starting Student receiver has a finite p moment. It follows
that E sup |V_t|^p is structural. Since
X_t=X_s+int_s^t V_r dr, the compact start also gives a structural
E sup |X_t|^p. Mixing the finite first-source population preserves
these bounds. Hence its endpoint-g logarithmic moment is finite
uniformly in the individual smooth classical stage.

This uses only the stated ordinary source support and upper stable
row bounds; it imposes no high velocity moment on an uncontrolled
new weighting and supplies no p>1 moment for the old-bit witness.

## 7. The full characteristic current, with no terminal weight

Use the SAME original law, original product source B_t, bounded
even q, and zero initial population as IRA/JBP. Work on a finite
positive lag interval, with epsilon fixed. At physical t=T-tau,
let the centered observation above use

    S=X+tau V+epsilon Z,
    eta=A tau^(sigma+1).

Denote its centered energy by E(T,tau), its parent variance by
V_c=m(t)c(t)(1-c(t)), and its stable face loss by B_eta, always
using the ONE critical-kernel posterior u. Define the frozen
source-test potential

    Phi_I(S)=int K_eta(F-S)Xi_c(I,u(F))dF.

It is finite by (NCD13)--(NCD14). At fixed eta,
|Phi_I(S)|<=C[1+log(2+|S|)] with a constant also depending on the
current positive mass and its logarithmic moment. Its first two
S derivatives are bounded by C_eta: differentiate K_eta, whose
first two derivatives are in L1, against the bounded Xi_c.

Consequently the complete original physical and source terms are

    J_D=-E_(M_t,Z) L_q^V[
                       g(V)Phi_I(X+tau V+epsilon Z)],
    S_D=E_(B_t,Z) g(V)Phi_I(X+tau V+epsilon Z).        (NCD16)

These retain the complete original velocity receivers. To justify
their full symmetric-PV limit, pair small marks and use the two
derivatives of g Phi: the relative ground bounds leave an
integrable C_eta g(V)[1+log(2+|X+tau V+epsilon Z|)] bound. On
large marks, bounded g and bounded g(v)log(2+|v|), together with
the finite original large-mark rate, give an integrable bound in
the original logarithmic X moment. No derivative of q is used.

The actual center c(t) is locally absolutely continuous whenever
the original moment/source ledger is used: its numerator and
denominator are the ordinary bounded endpoint-g moments, with
their complete generator and source terms. Its explicit
derivative drops out by (NCD5). Ballistic transport cancels the
explicit derivative of S exactly. Since eta'/eta=(sigma+1)/tau,
the complete characteristic identity is

    partial_tau E(T,tau)
       =J_D-S_D-(sigma+1)[V_c-B_eta]/tau.             (NCD17)

The bracket is nonnegative by (NCD10), at each frozen physical
snapshot and its actual ballistic-center distribution. Thus the
unconfined centered representation has removed terminal k and
its dilation reaction, with no infinite subtraction. It has also
changed the functional and source. J_D is a centered-test current,
not RKR's squared-loss current; S_D is the SIGNED source from
(NCD12). RKR's old nonnegative-loss inequality cannot be applied
to Xi_c by changing its name.

At the initial zero-mass face set E=0. The finite-source intensity
and moment bound above give E<=C_eta M_t(1) near that face, so its
zero limit is genuine. All statements precede any removal of the
positive lag floor and retain the established native limiting order.

## 8. The fine functional is large even for an exact spatial bit

Fix two centers S=+/-L e, L>0, with equal masses and opposite bits,
and no kinetic evolution in this calibration. Then

    D_a=T_a(2L e)/8=(1/4)log(1/a)+O_L(1),  a->0.     (NCD18)

Here is an elementary verification of the leading coefficient.
Take two disjoint fixed balls around the centers. On either ball,
the kernel centered at the other point is bounded independently
of small a. The identity

    (K-K')^2/(K+K')=K+K'-4KK'/(K+K')

shows that its integral differs by O_L(1) from the integral of the
local centered kernel. That integral is

    int_a^infinity P_t(B_r)dt/t=log(1/a)+O_r(1).

Indeed the stable tail bound gives 1-P_t(B_r)<=C_r t for small t,
and P_t(B_r)<=C_r t^(-d/sigma) for large t. Outside both balls,
the derivative-tail argument used in (NCD3) bounds the remaining
triangular-discrimination integral uniformly in a. There are two
local balls, yielding 2log(1/a)+O(1) for T_a and hence (NCD18).

In the kinetic spatial scaling eta=A tau^(sigma+1), this becomes

    D_eta=((sigma+1)/4)log(1/tau)+O_(A,L)(1).          (NCD19)

The two fixed labels are exactly spatially readable. Thus the
native small Brier fine budget cannot simply be claimed for D_eta.
This calibration does not refute a new argument that controls its
growth using the actual physical current in (NCD17); it identifies
the correct changed fine-scale obligation.

## Dependencies, provenance, and next action

- RKP v1 `d2e192bdf1acc218c770f314434f07260a7b53a8`: complete kernel
  comparisons and first two derivative bounds; its exact proof was read.
- IRA v1 `7efbe8391d8029c7603886bca2c22c2c7f0bf4b5`: original source
  and kinetic observation conventions, with full tails and limit order.
- KCO v2 `7ea22b4fa7b4aa2a0b4716b7de911d9b9b84816e`: exact probability
  convolution underlying the contraction (NCD7).
- NLA v2 `a0b78dd9cf86ae5c47327a3028c7754b878fd8e9` and JBP v1
  `8435117a14ed78899841d99957ccb64c3d01d5e1`: actual ordinary
  first-source product continuation and endpoint-g conventions.

The author derived these shift, pair, source, and full-current
identities while testing a centered alternative to IRA's terminal
confinement. Root requested explicit checks of finiteness, center
dynamics, source sign, and fine behavior. No external theorem beyond
the pinned stable bounds and KCO is needed. Written checks remain
distinct from formal verification.

Next action: determine whether J_D in (NCD17) admits a useful
one-sided estimate in terms of D and its nonnegative age deficit
WITHOUT converting Xi_c back to an infinite squared loss. Any
closing argument must also use the exact signed source S_D and
replace the old constant fine-risk contradiction by a valid bound
on the logarithmic growth in (NCD19). Until then this is a finite
alternative ledger, not a resolution of the target.
