# Independent audit of the live-label Gaussian source and near-bit interpolation

Date: 2026-11-17 UTC. Reviewer: `/root/product_current`.
Review mode: independent written reconstruction by a separate active agent;
no formal verification claim.

CANDIDATE_VERSION:
- LLS28 v2, `notes/receiving_live_label_gaussian_source_payment.md`,
  blob `12f94bb7bb1c9c144cc4ff0fc75151c92c8faba0`.
- NFI28 v1, `notes/receiving_near_bit_first_difference_interpolation.md`,
  blob `040f8c6b715545b29c935fd4468f87581242210e`.

VERDICT: **NO_GAP_FOUND at the stated same-prior scalar-source scope.**

## Scope checked and not checked

I read both complete frozen notes, CPB v2's complete stopped-law construction
and estimates (`9c264371414cff9e6206dfe9c9abb6c36147c00d`), and SFF27's
complete source/fine-family statement (`320742338a112dfbad318460c9729acc6d46aacc`).
I independently reconstructed the product rule, clipping compensators,
even-pair estimate, radial interpolation, Gaussian kinetic logarithm and
normalized powers. I checked these NEW applications of CPB/SFF; I did not
re-prove the entire older Hunt-selection/ancient-limit dependency chain.
No covariance-domain sign, all-contrast Hölder theorem, or unbounded
sublinear-gradient source theorem is certified by this review.

## 1. Actual law, stopped label and Gaussian source

Free coordinates Z=(X-tV,V) have no remaining deterministic kinetic drift;
a physical velocity mark is L_t w=(-tw,w). CPB11 provides a bounded
stopped clipped semimartingale F with continuous predictable variation,
pure-jump martingale bracket, original-bit fidelity and true receiver
values at box exit. A continuous box crossing creates no extra jump of F.
After the stop, F freezes while the original phase continues. Thus the
history-dependent interpretation in LLS1--2 is necessary and correct.

For a smooth test phi, the semimartingale product formula has the three
terms in LLS4: nominal F-weighted phase generator, phi dA, and the FULL
cross jump Delta F Delta phi. The bracket estimate and phase energy
justify that cross term after finite-annulus localization. A's continuity
precludes an omitted simultaneous finite-variation jump. Increment evenness
only removes the usual linear compensation, not the cross first differences.

After observation, the signed color sources are exactly opposite. The
Brier first derivatives are g0=u^2 and g1=(1-u)^2, so their difference is
1-2u. Pairing its convolution against the two Gaussian difference terms
gives precisely `-2 D(w)[U(Z+Lw)-U(Z)]`; the sign in LLS7 is correct.
The A term is bounded by its actual variation because |1-2U|<=1.

The Gaussian L1 translation estimate gives
`|Delta U|<=C min(1,kappa|w|)` uniformly in the sender. Its square has
stable integral C kappa^sigma. Cauchy--Schwarz on the ACTUAL joint
history/time/mark measure therefore gives exactly LLS10. No lower bound
for a color density, derivative of the posterior, or latent moment is
used. The positive covariance floor also makes the nominal Gaussian
physical source, covariance variation, and the convolved new sources
finite in L1 variation. The stated covariance-path regularity is enough
for the observed chain-rule argument; mere measurable covariance is
correctly restricted to source estimates alone.

## 2. Most fragile reconstructed step: clipped paired curvature

NFI1 is not assumed to follow from a clipped Hessian bound. Write
`clip(W)=W+(-W)_+-(W-1)_+` and keep the two convex Tanaka remainders.
At every sender, subgradients can be chosen so the coefficient of
`delta_w^2 W` is in [0,1]. Pairing plus and minus marks gives NFI3,
with all four nonnegative receiving convexity remainders displayed.

For each convex clipping function, stopped Tanaka gives
`E sum R <= E g(W_(H wedge tau))+E TV(A^W)` after dropping the
nonnegative initial value and any continuous Tanaka term. CPB7 bounds
the first term by the TRUE overshoot O_j; CPB2 bounds the second.
This has no M_j multiplier. Evenness gives the same integral for R(w)
and R(-w), and the raw paired curvature is bounded using the actual row
upper bound. Freezing after the original stop then proves NFI1.
A selected one-sided gray receiver set would destroy this pairing;
NFI explicitly excludes that use.

## 3. Near-bit interpolation and parameters

For nonnegative a,b,c,
`|a-c|+|b-c|<=|a+b-2c|+2c`. When the two signed differences oppose,
the excess is twice the smaller absolute difference, at most 2c.
With Y equal to the original bit's own error, this proves NFI5 for
EVERY even nonnegative mark weight. Its use of EY<=Delta is on the
same original law and does not move a row to a receiver.

Splitting at h_t=r/kappa_t, the small part is
`C sqrt(Delta K) r^(1-sigma/2)` by the actual F bracket. The large
part has curvature cost CDelta and sender cost
`C Delta K r^(1-sigma)` for sigma>1. With r=(Delta K)^(1/sigma),
both variable terms are exactly (Delta K)^(1/sigma). At sigma=1,
r=Delta K gives the stated logarithm; below one the full first-difference
weight is already integrable. These calculations verify NFI8--13,
including the fixed-sigma constants and Delta K<=1 regime.

For the kinetic Gaussian, direct inversion of the two-by-two scalar
Gram matrix (and tensoring with Id_d) yields
`L_s^T C_(s,T)^(-1)L_s=(a+2)theta^(-1)(T-s)^(-2/sigma) Id`.
Its sigma/2 power integrates to the exact logarithm in LLS12. Thus
there is no hidden inverse exponential floor cost in the source estimate.

The density-power color-gradient difference is
`p(P0^(p-1)-P1^(p-1))`, bounded by p||P||_infinity^(p-1); it has
no additional p-1 factor. The notes retain that distinction. After
normalization epsilon_z=eta/z, LLS yields the threshold b<1/3,
and NFI yields b<1/(1+sigma) above one and b<1/2 at and below one.
Every exponent follows by multiplying the actual source by z/eta.
SFF's log-uniform selection proof applies on these shorter intervals:
Z_min increases, log(Z_max/Z_min) increases, and Z_max=o(1/alpha).
The original branch exponent remains frozen and the fixed-alpha
classical limit is taken uniformly before alpha decreases.

## 4. Endpoint scope and limitations retained

The original-I and live-F observations have the SAME total P, and their
colored L1 difference is at most E|F-I|. The stated Brier and R_p
endpoint replacement estimates follow from their actual color-gradient
differences. They apply to the true stopped live label, not automatically
to a current-phase field after exit.

These results do not control the singular derivative of
`(P0P1)^(p/2)` for 0<p<1, a matrix-label derivative, or a normalized
conditional-copy law with changing color masses. They also do not beat
SGC's exp(Cz) integrating factor, create an earlier ordinary Brier fine
face, or supply the missing signed interior/covariance current. Both
notes state these boundaries accurately. No repair is requested.
