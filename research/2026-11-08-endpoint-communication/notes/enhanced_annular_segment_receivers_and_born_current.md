# Enhanced scalar annular receivers have a paid normalized birth current

Date: 2026-11-09 UTC. Author: `/root`. Abbreviation: EAS.
Status: **new auxiliary scalar source theorem; independent audit requested.**
The unrestricted target and the positive-age covariance estimate remain
unresolved. This note does not infer a hidden-mixture current bound from
a revealed-bin bound.

## 1. Purpose, exact inputs and scope

GSB, `gamma_stable_receiver_dyadic_reveal_born_current.md`, blob
`cfb435dc4e0f691e35cec53661e0001c5776df42`, realizes the segment tensor
as a bounded latent mark of a smooth additive source. Its birth-current
bound does not apply after that tensor mark is put into the posterior.
Here, in **one velocity dimension**, the segment contribution itself
is part of the actual positive birth density. A fixed positive stable
background supplies tails. Revealing the original jump annulus gives
an integrable birth-current bound despite a genuine cusp at its centre.

The exact segment identity is JSF/SSR, blobs
`e0188708ab2e323db9494e2faa0de5e1eea961cf` and
`8f47f6ada11c42eeccc6981fd85bf13532666ea2`. CBR, blob
`5dd3b3572b229db29b7b87e036d95964a0d24507`, supplies its paired
curvature majorant; SLC, blob
`6f839e31065f19a7f1d23f904088410ed41dde6e`, supplies the true
incoming/POST source square. These sources and GSB were read in full.
Only the fixed additive stable density and kinetic-copy relative
scores are used from GSB's primary-source interface. No variable-state
heat kernel regularity is assumed.

Fix `d=1`, `0<sigma<2`, a finite tagged phase/control prior `mu_i`,
and an actual predictable increment-even multiplier
`lambda_*<=k(z,w)<=Lambda_*`. A retained history may be part of `z`;
the physical phase projection is still `(x,v)`. The prior need not
have a density. Let `g_tau` be the same independent joint reflected
kinetic copy, of fixed amplitude `A<lambda_*`.

All constants below depend only on this structural data. They do not
depend on source continuity, the prior, its tag proportions, or the
annulus scale. Cases with an absent tag have zero current.

## 2. An actual annular segment kernel with a stable background

For `a>0`, define the trace kernel of the original annulus
`a/2<|w|<=a` by

    B_a(z,r)=1_(|r|<a)
       int_(max(a/2,|r|))^a (q-|r|)q^(-1-sigma)k(z,q)dq.
                                                               (EAS1)

This is exactly `B_(<=a)-B_(<=a/2)` from SSR in dimension one.
Let `p_(a^sigma)` be the centred additive stable density, and put

    H_a(z,r)=a^(sigma-2) B_a(z,r)+p_(a^sigma)(r).
                                                               (EAS2)

Its mass `A_a(z)=int H_a(z,r)dr` lies in a fixed interval
`0<A_-<=A_a<=A_+`. Indeed

    int B_a dr=int_(a/2)^a q^(1-sigma)k(z,q)dq.

The compact term is at most `C/a` on `|r|<a`; the stable density is
bounded below by `c/a` there. Thus, pointwise for all r,

    p_(a^sigma)(r)<=H_a(z,r)<=C p_(a^sigma)(r),
    H_a(z,r)<=C a^sigma |r|^(-1-sigma).              (EAS3)

Set `h_a=H_a/A_+`, so its incoming mass is at most one and at least
`A_-/A_+`. This is a finite positive even kernel. The eventual source
uses `h_a` as an actual increment density, with its actual variable
mass; it is not normalized separately at each source state.

## 3. The cusp is controlled exactly

For `0<r<a`, differentiation of the absolutely continuous radial
primitive gives

    partial_r B_a(z,r)
       =-int_(max(a/2,r))^a q^(-1-sigma)k(z,q)dq.

The first derivative is continuous at `a/2` and at `a`. Its only jump
is at zero, due to evenness. In distributions on the real line,

    partial_r^2 B_a
       =1_(a/2<|r|<a) k(z,|r|)|r|^(-1-sigma)dr
          -2[int_(a/2)^a k(z,q)q^(-1-sigma)dq] delta_0.
                                                               (EAS4)

No derivative of the measurable original row occurs. Combining this
with the additive stable scores and EAS3 gives

    |partial_r h_a|<=C a^(-1)h_a,
    |partial_r^2 h_a|
       <=C a^(-2)h_a dr+C a^(-2)delta_0.            (EAS5)

The second estimate is an inequality of measures. Treating it as a
bounded pointwise relative second score would lose the central cusp.

## 4. Copied birth posteriors: first score and cusp-improved Hessian

At a literal true source birth, let

    P_i^a(o)=int mu_i(dz) int h_a(z,r)
                         g_tau(o-z-(0,r))dr,
    p_i(o)=int mu_i(dz) g_tau(o-z).
                                                               (EAS6)

The attached future coefficient can be any actual even latent
multiplier in the fixed structural interval. It is not reassigned
to an observed state. Write `epsilon=tau^(1/sigma)`.

When `epsilon<=a`, the copy's first relative velocity score gives
`g_tau(o-z-(0,r))>=c g_tau(o-z)` for `|r|<=epsilon`.
Since `h_a>=c/a` on this interval,

    P_i^a>=c(epsilon/a)p_i.                         (EAS7)

Velocity derivatives of EAS6 can fall on the receiving kernel.
The measure derivative in EAS5 and EAS7 imply

    |partial_v P_i^a|<=C a^(-1)P_i^a,
    |partial_v^2 P_i^a|
       <=C a^(-2)(P_i^a+p_i)
       <=C(a epsilon)^(-1)P_i^a.                  (EAS8)

For `epsilon>=a`, derivatives instead fall on the fixed copy, giving
relative first and second bounds `C/epsilon` and `C/epsilon^2`.
The source prior and its row may be singular or history-dependent;
these arguments fix the incoming state before differentiation.

Let `b_a=P_1^a/(P_0^a+P_1^a)` and `v_a=b_a(1-b_a)`.
For `epsilon<=a`, the usual quotient identities give

    |partial_v b_a|<=C v_a/a,
    |partial_v^2 b_a|<=C v_a/(a epsilon).           (EAS9)

The first inequality also compares ambiguity at two observed
velocities a distance at most a apart, with a uniform factor.
Consequently, for `|w|<=a`,

    |delta_w^2 b_a|
       <=C v_a min{|w|^2/(a epsilon), |w|/a}.       (EAS10)

This uses the centred second difference for the first bound and
the two first differences for the second. It does not falsely give
a pointwise second score at the birth time itself.

## 5. An integrable normalized born-current bound in every scalar order

Let `U_a(o,w)` be CBR1.3's nonnegative curvature-sensitive majorant
for this actual birth posterior and its actual attached coefficient.
Let `C_a(tau)=int P^a int U_a nu`, and let
`r_a(tau)=int P_0^a P_1^a/P^a`. EAS10, the bounded latent coefficient
contrast, and the completed-square large-mark estimate give

    U_a<=C v_a^2 min{|w|^2/(a epsilon), |w|/a,1}
                  when epsilon<=a.                (EAS11)

Integrating separately over `|w|<=epsilon`,
`epsilon<|w|<=a`, and `|w|>a`, then using
`int P^a v_a^2<=r_a/4`, proves

    C_a/r_a<=C B_sigma(a,tau),                     (EAS12)

where one can take the following nonincreasing function of a:

    if 0<sigma<1:
        B_sigma(a,tau)=1/max(a^sigma,tau);

    if sigma=1:
        B_1(a,tau)=1/tau                         for a<=tau,
                    [1+log(a/tau)]/a             for a>tau;

    if 1<sigma<2:
        B_sigma(a,tau)=tau^(-1) min(1,tau^(1/sigma)/a).
                                                               (EAS13)

For `tau>=a^sigma`, the ordinary copy scores give `C/tau`, as
included here. For `tau<a^sigma`, the small-mark integral is
`C epsilon^(1-sigma)/a`; the middle integral is respectively
`C a^(-sigma)`, `C log(a/epsilon)/a`, or
`C epsilon^(1-sigma)/a`. These verify all three cases, including
the logarithm at order one.

In particular the cusp is harmless after integration in copy time:

    int_0^H C_a(tau)/r_a(tau) dtau
       <=C[1+log(1+H/a^sigma)].                    (EAS14)

Above order one, the improved fine-copy exponent is
`tau^(1/sigma-1)`, which is integrable. The bound is uniform in the
positive fine-copy floor and in the arbitrary tagged prior.

## 6. Reveal original annuli and recover the exact finite-core flux

Fix R and set `beta=2-sigma`, `a_j=R 2^(-j)` for `j>=0`, and

    q_j=(1-2^(-beta))2^(-j beta),       sum q_j=1.
                                                               (EAS15)

Then `sum sqrt(q_j)<infinity`. Revealing the discrete original
annulus index J gives birth risk and majorant

    r_rev=sum_j q_j r_(a_j),       C_rev=sum_j q_j C_(a_j).

For the SAME incoming prior, put
`Q_i^u=(mu_i*_v p_u)*g_tau` and
`r(u)=int Q_0^u Q_1^u/(Q_0^u+Q_1^u)`.
The risk is nondecreasing in u by the stable convolution semigroup.
EAS3 compares `P_i^(a_j)` componentwise with `Q_i^(a_j^sigma)`;
hence it compares their risks with structural constants. Since
`B_sigma(a,tau)` is nonincreasing in a, the elementary negative
covariance inequality for oppositely ordered sequences gives

    C_rev/r_rev<=C sum_j q_j B_sigma(a_j,tau).       (EAS16)

Tonelli, EAS14 and `sum j q_j<infinity` now yield

    int_0^H C_rev/r_rev dtau
       <=C[1+log(1+H/R^sigma)].                    (EAS17)

Variable incoming annulus masses do not invalidate this argument:
each UNNORMALIZED colored birth is componentwise comparable with
the same prior followed by the indicated additive convolution.
No separate normalization by each annulus's tag fraction is used.

Let `G_R^i` denote the unlabelled aggregate true birth measure before
copying. The positive definition and telescoping annuli give exactly

    G_R^i=(1/A_+){(1-2^(-beta))R^(sigma-2) J_R^i
                                  +mu_i*_v Xi_R},
    Xi_R=sum_j q_j p_(a_j^sigma).                  (EAS18)

Thus the exact original segment flux itself enters this positive
birth population, together with a specified additive background.
It is not retained merely as an unobserved multiplicative tensor
mark. In this scalar theorem the tensor is a scalar measure.
The revealed posterior still depends on the annulus index; EAS17
is not silently applied to the hidden aggregate in EAS18.

## 7. A genuine variable-rate source pays the annulus reveal

Use one actual marked channel for each j, with predictable increment
compensator

    kappa_R q_j h_(a_j)(Z_(t-),w)dw dt,
    kappa_R=c_* R^(-sigma).                        (EAS19)

EAS3 gives

    sum_j kappa_R q_j h_(a_j)(z,w)
       <=C c_* sum_j (a_j/R)^2 |w|^(-1-sigma).

Choose the structural `c_*>0` so the sum is at most half the
actual original lower floor. All channels then arise by disjoint
marking of actual jumps. Their total rate is at most `kappa_R`.
Each individual rate `a_j(t)` is bounded by `kappa_R q_j` but need
not be constant; the original row and incoming history are retained.

For nonnegative smooth f with `int f<=1-vartheta`, define, as in SSR,

    W^j_(t,tau)=1+(kappa_R q_j)^(-1)
       int_0^t f(tau+t-s)[dN_j(s)-a_j(s)ds],
    rho_(t,tau)(J=j,dz,dI)
       =q_j E[W^j_(t,tau) delta_(Z_t,I)].           (EAS20)

Every weight is at least vartheta. On a fixed diagonal it is a
true count martingale, also conditionally on the initial tag.
Its second moment gives the joint comparison with
`pi_t(J=j,dz,dI)=q_j mu_t(dz,dI)`:

    ||rho-pi||_TV
       <=kappa_R^(-1/2)||f||_2 sum_j sqrt(q_j)
       <=C R^(sigma/2)||f||_2.                     (EAS21)

This retains the tag, physical state and revealed annulus together.
The ordinary label is independent; the actual descendant label is
not claimed to be independent. The aggregate is one variable-rate
SSR-type compensated-count weight, with an even full-tail source
dominated by a fixed structural stable density. Its sub-sigma
receiver moments are uniform for `R<=1`.

The exact directed phase source in bin j is
`q_j f(tau)(g_j-m_j)`, where `g_j` is the true h-annular receiver
of the ordinary prior and `m_j` its ACTUAL incoming rate-weighted
partner. It preserves `(X,I,J)`. The spatial directed reaction
is zero, while the full phase source is

    S=f sum_j q_j[Err_(m_j)(b_(rho,j))
                              -Err_(g_j)(b_(rho,j))].
                                                               (EAS22)

Here `m_j<=mu` and `rho_j>=vartheta mu`, using the normalized
bin population. SLC therefore gives
`S_+/(r_rho+eta)<=f/vartheta` for `eta>=0`.
The negative birth square contains the exact annular segment
contribution and its fixed background, each tested with its
retained bin posterior. More precisely,

    Err_(g_j)(b_(rho,j))
       =r(g_j)+int g_j(b_(g_j)-b_(rho,j))^2.        (EAS23)

No birth posterior is substituted for the actual cohort posterior.

At fixed positive copy floor, countable-bin currents are realized
using the aggregate local-moment cutoff and uniform copy scores,
as in GSB. Perspective Lipschitz continuity and EAS21 pay all four
signed spatial-current faces and the extra discrete-label information.
The fine-copy face is taken only after that realization. The same
deterministic dyadic outer-radius selection as DRS has a summable
additional TV allowance. These statements concern complete signed
currents and actual finite information jumps.

## 8. Exact gain and remaining obligations

In scalar velocity, every order `0<sigma<2` now has a true positive
source whose birth contains the exact annular segment flux, whose
revealed-bin normalized birth current is integrable down to zero
copy, and whose annulus reveal is paid in an actual source-cohort
population. The rough incoming row causes a controlled cusp, not
an unrecorded bounded relative second derivative.

The actual descendant at positive physical age still need not have
any of these birth derivative bounds. The ordinary-prior tensor in
the additive compensated-count source is also distinct from the
weighted tensor in the cohort's current. EAS22--23 retain that
distinction and the receiving refit. A multiplicative aligned source
could address the second distinction only after its own law and
profile budgets are rebuilt; no such conclusion is used here.

In dimensions greater than one, arbitrary angular dependence of the
original row prevents the scalar derivative argument in EAS4--5.
No all-dimensional extension is claimed. The unrestricted target,
including its general scalar positive-age covariance gate, remains
open.
