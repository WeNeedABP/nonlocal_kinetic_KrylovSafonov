# A conserved readable tag forces normalized ambiguity to diverge on physical-age diagonals

Date: 29 October 2026. Author: `/root/binary_current`.
Status: written actual-law auxiliary theorem; author checked; independent
reconstruction requested. The unrestricted target remains unresolved.

This note uses the full signed current identity of SFC and the squared
ambiguity bound SAC. It retains the original predictable kinetic law.
Its conclusion is a necessary concentration property of an actual LSP
tag, not a generic static nonuniformity example.

## NAD1. Setting

Let `(I,X_t,V_t)`, `0<=t<=T`, be a conservative actual kinetic law with
`X'=V`, immutable initial tag `I in {0,1}`, positive tag probabilities,
and predictable increment-even jump multiplier in `[lambda,Lambda]`.
There is no continuous velocity martingale and no symmetric-truncation
velocity drift. Assume stochastic continuity at every deterministic
time and the finite sub-sigma initial moment used by LSP/MRP. Their
uniform maximal moment estimate then applies on this fixed interval.

Use the standard UNREVEALED reflected future kinetic copy from SFC:

    N_h = A integral_0^h (w -> (-r w,w))_# nu(dw) dr,
    0<A<=lambda/2,      nu(dw)=|w|^(-d-sigma)dw.

Its additive noise has positive density `g_h`. Write, at each physical t,

    p_h(t,o) = density of Z_t+Y_h,
    b_h(t,o) = E[I | Z_t+Y_h=o],
    v_h=b_h(1-b_h),
    D(t,h)=integral p_h v_h,
    A2(t,h)=integral p_h v_h^2,
    M(t,h)=A2(t,h)/D(t,h).                            (NAD1.1)

Both tag masses are positive and g_h is strictly positive, so D(t,h)>0
for every h>0. Also `0<M<=1/4`.

Assume the tag is readable from phase at almost every physical time:

    I=chi(t,Z_t),         dt times law-almost everywhere. (NAD1.2)

LSP gives the stronger spatial version `chi(t,X_t)`. No ordinary phase
density, Markov property, or source-receiver symmetry is assumed.

## NAD2. Exact directed identity for an immutable label

Let `T_res(t,h)` be the BCI passive binary current for the ORIGINAL
latent residual multiplier `k_t(w)-A`, with the same prior and g_h.
The immutable tag has no live-color jump or source term. SFC's
perspective calculation therefore gives

    (partial_t-partial_h)D(t,h) = -T_res(t,h).       (NAD2.1)

For clarity, the tag-weighted measure evolves by the original jump
flux weighted by I. Its observed flux is
`p_h[a_h b_h+c_h]`, with
`a_h=E[k-A|O_h]` and `c_h=Cov(I,k|O_h)`.
The covariance is retained. The reference commutator from SFC1 cancels
the additive A contribution exactly, just as in SFC3. There is no
source term from treating I as a smooth state function: it is a fixed
random label throughout this calculation.

SAC applies to this residual, whose lower bound is at least lambda/2.
SFC2 supplies the needed first and second relative velocity scores.
Consequently

    T_res(t,h) <= C A2(t,h)/h = C D(t,h) M(t,h)/h.   (NAD2.2)

On every rectangle bounded away from h=0 the current is integrable
and bounded by the ordinary relative-score estimates. Thus (NAD2.1)
is a distributional directional derivative with locally integrable
right side. After the linear change `(t,h) -> (t+h,h)`, its
representative is locally absolutely continuous on almost every
diagonal. The actual risk is the correct representative: weak
continuity of the tagged phase law and L1 continuity of the reference
convolution make D jointly continuous for h>0.

## NAD3. The diagonal trace is zero

Fix a deterministic `t0 in (0,T]` at which I is phase-readable. Then

    D(t0-h,h) -> 0 as h decreases to zero.            (NAD3.1)

This is not obtained by substituting a moving time into a fixed-time
approximate-identity statement. Here is the needed direct proof.
Approximate the readable tag at t0 in L2 by a bounded continuous
function phi(Z_t0), with values in [0,1]. Since Z is stochastically
continuous at t0 and Y_h tends to zero in probability,

    phi(Z_(t0-h)+Y_h) -> phi(Z_t0) in L2.

The conditional mean minimizes squared error among all estimators of
I from the observation. Hence the limsup of D(t0-h,h) is bounded by
`E|I-phi(Z_t0)|^2`. Let the approximation error decrease to zero.
This proves NAD3.1 without a density or continuity assumption on chi.

## NAD4. Actual normalized ambiguity must have an infinite logarithmic tail

For almost every readable `t0` and every `0<H<t0`,

    integral_0^H M(t0-h,h) dh/h = infinity.          (NAD4.1)

More precisely, at every `0<r<H` on such an absolutely continuous
diagonal,

    log[D(t0-H,H)/D(t0-r,r)]
       <= C integral_r^H M(t0-h,h) dh/h.            (NAD4.2)

Proof. Put `z(h)=D(t0-h,h)>0`. Equations NAD2.1--2 give

    z'(h)=T_res(t0-h,h) <= C z(h)M(t0-h,h)/h

almost everywhere on each compact subinterval of (0,H]. Divide by z
and integrate. This gives NAD4.2. Its left side tends to infinity by
NAD3.1, proving NAD4.1.

The conclusion may also be read as a precise sufficient exclusion
criterion: if the normalized ambiguity has a finite logarithmic
integral on a positive-measure collection of these diagonals, a
nontrivial phase-readable immutable tag cannot exist on that law.
This additional integrability is NOT proved from stable ellipticity.

The result does not conflict with finite Dini Bayes risk. Dini control
of D is an unnormalized bound. Here M is the mean posterior ambiguity
under the probability density `p_h v_h/D`; small total risk can be
carried by a rare set whose posterior stays far from zero and one.

## NAD5. Gaussian risk transfers to small stable observation noise

The following elementary information estimate is useful for applying
LSP's quantitative Gaussian trace rate. Let (I,X) be any binary tagged
prior, let Y be independent additive observation noise, and let G be
an independent standard Gaussian in the position dimension. For r>0,

    Risk(I | X+Y)
       <= Risk(I | X+rG)
          +C E min(1,|Y|/r).                         (NAD5.1)

The same inequality holds after integrating an exactly observed time.
To prove it, use the optimal [0,1]-valued Gaussian posterior as an
estimator on `X+Y+rG`; this is a randomized estimator using the
available observation X+Y, so its risk bounds the optimal risk above.
Compare its squared error with the same estimator on X+rG. The loss
is bounded by one, while the two conditional observation densities
differ in L1 by at most
`E ||gamma_r(.-Y)-gamma_r||_1 <= C E min(1,|Y|/r)`.
This uses the Gaussian L1 gradient bound only and is prior-uniform.

For the SFC spatial noise, `E|Y_h^x|^beta <= C h^[beta(1+1/sigma)]`
for every `0<beta<min(1,sigma)`. Choose
`r=h^[(1+1/sigma)/2]`, and use `min(1,z)<=z^beta`.
Observing the noisy velocity in addition to noisy position can only
lower the optimal risk. Thus LSP1.5/LSP4.3 imply

    integral_0^T D(t,h)dt
          <= C [log(1/h)]^(-theta),    h small,     (NAD5.2)

with exactly LSP's positive exponent theta. This argument transfers
its Gaussian rate without claiming a pointwise comparison between
Gaussian and stable densities or conditioning on an unobserved noise
scale.

## NAD6. Quantitative averaged divergence for the actual LSP law

Fix `0<H<a<b<=T` and J=[a,b]. Under the uniform phase moment bound
and positive fixed tag probabilities, there is c_H>0 such that

    D(t,H)>=c_H for every 0<=t<=T.                  (NAD6.1)

Indeed choose a common compact latent ball containing at least half
of each tag mass at all t, by the moment estimate. On one fixed
observation ball, each convolved tag density has a positive uniform
lower bound from strict positivity and continuity of g_H, while the
total observed density is at most ||g_H||_infinity. Integrate
`p_0 p_1/(p_0+p_1)` over that observation ball.

Integrating NAD4.2 in t0 over J and applying Jensen's inequality to
the logarithm, then NAD5.2, gives constants c,C0>0 such that

    integral_J integral_r^H M(t0-h,h) dh/h dt0
          >= c |J| log log(1/r)-C0                (NAD6.2)

for all sufficiently small r. More explicitly,

    integral_J log[D(t0-H,H)/D(t0-r,r)]dt0
      >= |J|log c_H
          -|J|log[(1/|J|) integral_J D(t0-r,r)dt0]
      >= theta |J|log log(1/r)-C0.

The time interval in the last risk integral lies inside [0,T], so the
global averaged LSP rate applies. No pointwise-in-time rate is used.
This proves the quantitative statement for the SAME actual LSP law.

## NAD7. Exact scope and continuation obligation

NAD4 and NAD6 are new dynamic consequences of tag conservation and
readability. They retain physical time, the actual coefficient, the
full infinite-activity current, and the diagonal boundary trace.
They do not prove a contradiction: normalized ambiguity may have the
required divergent tail while total Bayes risk has a finite Dini
integral. A proof must now bound this normalized concentration (or
use another actual-source mechanism); an estimate of raw uncertainty
alone cannot be substituted.

The theorem is stated for the conservative law. Applying it to a
stopped law without paying killing-information terms would be wrong.
The finite-alpha original sharp field is not exactly its initial tag;
its live cross/source terms are not included here. This note uses the
already established LSP limit and does not exchange the alpha and
auxiliary-scale limits.

Dependencies read and used:

- `../../standard_unrevealed_future_copy_balance_20261027a.md`,
  blob `e408d5a447d86aa2e26fb8b807dcd2c12fbe1967`, SFC1--3.
- `../../limiting_spatial_label_partition_20261027a.md`,
  blob `fc5d60fc9df3e06617f88ccbd0804a31ef7549d0`, LSP1--7.
- `binary_squared_ambiguity_current.md`, SAC1--3, initial source
  `ec8c7d7969fa34837f96dcd64cad3fe875173d6e`.

No new external theorem is needed beyond elementary conditional
expectation, density of bounded continuous functions in L2 of a finite
Radon measure, and the explicitly cited saved actual-law identity.
