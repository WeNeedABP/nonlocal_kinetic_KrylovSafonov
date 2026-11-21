# PXT36 — Actual stable jumps allow a logarithmically singular receiver mean

21 November 2026. Author: `/root/height_particles`.
**Scoped interface test, version 2; not a native-field or target counterexample.**
Version 2 incorporates the independent review's trace and filtration
precision. V1 is preserved under `../versions/` at blob
`4e79b1e8843cf5c7fdd8538a696a62e1937256a8`.

This is a time-dependent extension of OSD36's multiplicative height
diagnostic. It tests precisely the unproved optional trace of PGS36's
predictable receiving mean M. The physical law is a genuine full stable
pair, the crossing is an honest stopping time, the height is finite and
has zero positive source, and the mean nevertheless has an infinite
lower limit at that crossing. The missing COMMON native fields and
their pair comparison are not supplied by this test.

## 1. A genuine stopped transverse crossing

Work in d=1. Let V_0,V_1 be independent symmetric stable velocity
processes with a fixed constant row in the original ellipticity interval,
and let X_i'=V_i. Choose initial velocities -1 and +1 and a small
negative relative position R_0=X_1(0)-X_0(0). Let

    R=X_1-X_0,       W=V_1-V_0.

Stop the transverse experiment at zeta, the first exit of W from [1,3]
or of R from a fixed bounded interval containing zero, also capped at a
fixed small T. On the live part, R is strictly increasing and

    1<=R'=W<=3

at ordinary times. Let S be its first zero before zeta. This crossing
has positive probability: for sufficiently small T, both actual stable
velocities stay within a fixed small distance of their initial values
with positive probability, and choosing |R_0| smaller than that sweep
distance ensures S<T on the same event. This uses only stochastic
continuity/the usual full stable maximal bound, not a changed law.

Define the predictable coefficient

    b_r=1_(r<=zeta) log_+(1/|R_r|),                   (X1)

assigning any finite value, say zero, at R_r=0. R is continuous, and
1_(r<=zeta) is predictable; the displayed Borel composition is therefore
predictable. Its arbitrary value at the zero level has no effect on the
dt compensator. The monotone change of variables gives the pathwise bound

    integral_0^T b_r dr
       <=integral_R log_+(1/|a|)da=2.                (X2)

The same argument pays b log(1+b) and b^2. In particular the logarithmic
blowup is time-integrable on every retained transverse path.

Although the two PHYSICAL stable paths are independent, the height
constructed below uses their relative position and is adapted to the
JOINT filtration. The augmented parents are therefore not independent.
No conclusion about an independent-augmented-parent trace theorem is
claimed from this pair version alone.

There is also a single-parent variant requiring no extra latent path:
take R=X_0-x_line(t) for a deterministic affine line of speed v_line,
choose the initial velocity so W=V_0-v_line lies in [1,3], and use the
same true cone stop. Its first line hit has positive probability by the
same small-noise event, X2 is unchanged, and the height below is adapted
to the ORIGINAL single-parent marked filtration. This variant already
rules out an unrestricted finite-mean trace principle at every honest
position-hitting time. A pair-crossing theorem with extra independent
augmentation or shared native-field premises remains outside the test.

## 2. The actual finite-rate channel and multiplicative height

In physical copy 0 mark a genuine base channel j(V_0-)rho(u)du as in
GRC, without removing any physical jumps. Let N be its count and

    lambda_r=j(V_0(r-))<=c0

its predictable rate. Keep all independent marking uniforms in the
filtration; the original full stable physical law is unchanged.
Define the positive stochastic exponential explicitly by

    Y_t=exp[-integral_0^t lambda_r b_r dr]
                      product_(tau in N, tau<=t) (1+b_tau),
    H_t=1+Y_t.                                      (X3)

There are almost surely finitely many base-channel events on [0,T].
They avoid the predictable crossing S because their compensator is
absolutely continuous in physical time. At every such event b_tau is
finite. Equation X2 makes the exponential factor finite and positive.
Thus H is finite, positive and cadlag on the entire strip, with
H_0=2 and finite pathwise supremum.

The exact differential is

    dY_t=Y_(t-) b_t[dN_t-lambda_t dt].               (X4)

After the usual localizations this is a nonnegative local martingale,
hence a supermartingale. The optional source inequality holds with A=0
and E H_t<=2. Every bounded increasing concave transform of H has its
favorable actual concavity debit. There is no hidden physical drift:
only the added height coordinate has the compensating negative drift.
All original physical marks, including those not in N, remain present.

## 3. Its conditional receiver mean has no finite crossing trace

At an event of this SAME base physical channel, the actual post-jump
height is exactly

    H_post=1+Y_(t-)(1+b_t).

It is independent of its new receiving u once the pre-jump history is
fixed. Therefore PGS's conditional base receiving mean equals

    M_t=1+Y_(t-)(1+b_t).                            (X5)

On the event S<zeta, the count N has no event at S. The finite product
and continuous compensator in X3 therefore give Y_(t-)->Y_S>0 as
t approaches S from either live side. Since R_t tends to zero
transversely,

    lim_(t->S, t!=S) M_t=infinity,
    integral_(S-epsilon)^(S+epsilon) M_t dt<infinity  (X6)

for a sufficiently small path-dependent live neighborhood. The value
assigned at S itself is merely a compensator version on a dt-null set.
The specified PUNCTURED LOWER-LIMIT trace in X6 is infinite. Assigning
a finite value at S is still compatible with lower semicontinuity,
which allows a downward point value; lsc alone cannot identify that
assigned value with the punctured trace.

GRC's receiver-height reservoir, PGS's predictable good-source cutoff,
and its pathwise receiver-mean clock all remain valid in this example.
For every finite threshold L, sufficiently close to S the good-source
channel {M<=L} is absent along this path. The actual physical process
nevertheless crosses continuously there.

## 4. Exact lesson and limitation

An optional bound for the ACTUAL own height, full even stable physical
rows, favorable bounded concavity remainders, and a finite receiver-mean
clock do not alone force a finite optional trace of that receiver mean.
PGS's ordinary-time source sets cannot be substituted at a crossing
without an additional native argument.

This construction does NOT provide deterministic complementary native
height fields with the required sharp pair comparison, the original
classical approximation, or a target counterexample. In fact the two
independent additive physical laws have ordinary overlapping phase
densities. The extra shared native structure is precisely what a valid
communication proof must use to rule out an analogous receiver-mean
singularity in the actual problem.

## Sources and relation to prior work

- OSD36, `direct_optional_survival_debit_and_sharp_birth_cost.md`,
  `1689b5f3cc5669909079f596661a32554b04c1f3`, supplies the earlier
  constant-b multiplicative martingale and sharp short-strip birth cost.
  X1 adapts that existing device to a genuine transverse crossing;
  the stochastic exponential itself is not claimed as new.
- PGS36, `particle_predictable_receiver_mean_and_spatial_sublevels.md`,
  `2072c9abdaf9bcf1747f461bd4b986c62617695f`, is the exact optional-trace
  interface being tested.
- RCL32, `../../2026-11-19-morning-continuation/notes/receiving_randomized_crossing_level_source_domination.md`,
  `aedc363fa189b64c09dce2145bec46da37557fa7`, records the honest monotone
  crossing clock and the same-time coarea factor. No fixed-level
  occupation domination is imported from it.

