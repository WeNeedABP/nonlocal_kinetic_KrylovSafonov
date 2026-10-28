# All-order extension of the actual pair and rank fractional estimates

Date: 2026-10-28. Author: `/root/mixed_current`.
The all-order slab input was pointed out by `/root`.
Status: auxiliary actual-law extension; independent audit requested.

Inputs read in full where used:
`velocity_slab.md`, blob `3f65b913c359299715b94c7002dc9d2f8d9a5619`,
VS1--3, and POF2--3 in
`entropy_approximation_poisson_occupation_fourier_sharpening.md`, blob
`9e53d259ef31e2cb7fb4a6857662e22623f8458a`.
The present note extends PCT/PFR to every sigma in (0,2), while retaining
bounded jumps in the actual law so that the pair moment identities apply.

## PFA1. Recover the positive-power slab bound after genuine truncation

Use the one-dimensional bounded-jump actual law of PCT, with jump support
|w|<=R_0 and the stable lower and upper bounds there. Its independent-pair
relative velocity W has the actual predictable density K_pair=K+K', with
the corresponding doubled bounds. For sigma<=1 choose p in
[sigma/2,sigma) from VS1 for these bounds and put epsilon=sigma-p>0.
For sigma>1 use p=1 and epsilon=sigma-1. In both cases 0<p<=1 and p<sigma.

The exact saved full-kernel barrier is

    F_a(y)=(a^2+y^2)^(p/2),
    L_full F_a(y)>=c(a+|y|)^(-epsilon).                (PFA1.1)

The case p=1,sigma>1 follows directly from convexity and the full positive
tail as in POF3. For sigma<=1 it is VS1's tail-dominates-negative-part
construction. Both apply to arbitrary predictable increment-even kernels.

One must not apply (PFA1.1) unchanged to the bounded-jump law: its proof
uses full stable tails. Instead extend the ACTUAL kernel, only for the
purpose of evaluating this test, by any fixed admissible stable density
on |w|>R_0. Since p<=1,

    |F_a(y+w)-F_a(y)|<=|w|^p,

uniformly in y,a. The added generator tail consequently has absolute value
at most C R_0^(p-sigma), independent of y,a and the actual history. Thus

    L_actual F_a(y)
       >=c(a+|y|)^(-epsilon)-C_(R_0).                (PFA1.2)

No process is changed or replaced in this step. Apply the true bounded-jump
martingale formula to F_a(W), subtracting its initial value. Its increments
are bounded by |Delta W|^p. The actual stable upper bound gives the stopped
p-moment estimate of POF2 (it only uses the upper bound, so truncation
does not invalidate it). On a time interval J of length T_J this gives

    int_J E(a+|W_t|)^(-epsilon)dt
       <=C[T_J^(p/sigma)+T_J R_0^(-epsilon)].

In particular, for small a,

    int_J P(|W_t|<=a)dt <=C_J a^epsilon.             (PFA1.3)

Localization, fixed-a bounded generator estimates and bounded-jump moments
justify the unbounded test. The TOTAL terminal increment
F_a(W_d)-F_a(W_c) is integrable by its bound |W_d-W_c|^p; this is not a
claim that the sum of absolute small-jump p-powers is integrable, which
would be false for p<sigma. The estimate is uniform in the initial relative
velocity and in a deterministic slab center, as in POF3.

## PFA2. All-order pair position and density-distribution estimates

The convex pair-position identity from PCT uses only finite second
moments and remains unchanged:

    int_J E[1_(|Y_t|<=r) W_t^2]dt <=C_J r,
    Y=X-X'.

Split the position event at |W|=a and use (PFA1.3):

    int_J P(|Y_t|<=r)dt <=C_J[a^epsilon+r/a^2].

With a=r^[1/(epsilon+2)], obtain

    int_J P(|X_t-X'_t|<=r)dt <=C_J r^delta,
    delta=epsilon/(epsilon+2)>0.                     (PFA2.1)

The compact-mollifier calculation in PFR2 now yields

    int_J int p_r(t,x)^2 dxdt
       <=C_J r^[-2/(epsilon+2)],
    rho in L2(J;H^(-s)(R)) for every s>1/(epsilon+2).
                                                            (PFA2.2)

Here rho denotes the actual spatial measure-valued distribution, not an
assumed Lebesgue density. The bounded-jump exponential-moment argument
in PFR3 gives the same H^(-s) assertion for the signed momentum, with
only a squared logarithm in its mollified L2 bound. Since
1/(epsilon+2)<1/2, there is a genuine improvement over arbitrary finite
measures for EVERY sigma, though the improvement can be very small.
Spatial atoms are excluded for almost every deterministic time.

## PFA3. All-order fractional rank modulus

The regularized Rice expression splits as

    E_pair int_J phi_r(Y_t)|W_t|dt
       <=C_J[a^(-1)+a^(epsilon+1)/r].

Taking a=r^[1/(epsilon+2)] gives

    E TV_J(M_r)<=C_J r^[-1/(epsilon+2)].             (PFA3.1)

The CDF smoothing error is at most C_J r^delta by (PFA2.1). Combining
the two exactly as in PFR4 and taking
r=h^[(epsilon+2)/(epsilon+1)] yields

    E int_J |M(t+h)-M(t)|dt
       <=C_J h^[epsilon/(epsilon+1)].               (PFA3.2)

Thus locally in time the actual rank belongs in expectation, and almost
surely, to W^(alpha,1) for every alpha<epsilon/(epsilon+1).
For sigma>1 and epsilon=sigma-1, these formulas recover PFR exactly.

The exponent remains strictly below one. The singular-BV free rank
example in PCT belongs to every W^(alpha,1), alpha<1, and still fails the
Lusin-N property. Therefore this all-order extension does not prove the
conditional crossing-time absolute continuity or rank renormalization
needed by CBL or its intrinsic rank-trace bridge.

## PFA4. Dimension and scope

The rank statements above are one-dimensional. For a higher-dimensional
bounded-jump law, projection onto a fixed velocity direction has a stable
lower bound on a smaller retained interval, obtained by integrating
transverse marks inside the original jump ball. The same argument then
gives (PFA2.1) for the corresponding position SLAB, with structural
constants. This also excludes spatial atoms almost everywhere in time.
No product estimate across directions or multidimensional rank coordinate
is inferred here.

For that projection, actual marks may remain outside the smaller interval.
Compare the actual outer part with the fixed full stable extension in
absolute value; both are bounded by C|w|^(-1-sigma), so their discrepancy
acts on F_a by at most C r_0^(p-sigma), where r_0 is the smaller retained
radius. It is not necessary to assume that the projected kernel vanishes
outside r_0 or that this discrepancy has a favorable sign.

These estimates use the actual full small-jump compensator. The fixed
large-jump truncation is genuine and was already authorized by the
absolute-continuity reduction; the artificial tail in PFA1 is solely an
operator comparison for a test function and never a replacement law.
