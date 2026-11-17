# Audit of the complete ground-transform Hellinger comparison

Date: 2026-11-17 UTC. Reviewer: `/root/audit_pressure`.

```text
CANDIDATE_VERSION: GHC27 v1, blob 8c9abb0ca55891f7939345b1d1786cb199bdbc34
REVIEW_MODE_AND_ACTUAL_PROVENANCE: Separate-worker full reconstruction.
SCOPE_CHECKED_AND_NOT_CHECKED: Uniform full-phase Hellinger jump rate,
 exact square-root likelihood drift including compensation, whole-path
 total variation convention, common initial mixture, and deletion of
 one genuine finite reset. No spatial density, Borel-decoder ballistic
 transfer, fast-reset trace theorem, or target regularity checked.
VERDICT: NO_GAP_FOUND
```

The complete source and its exact local hash were read. NLA's complete
natural likelihood/canonical drift and NML's actual-law conventions
had previously been read in full. This is a written mathematical audit,
not formal verification.

## 1. The uniform rate includes the entire receiving tail

For r=g(v+w)/g(v), bounded logarithmic first derivatives of g give
|sqrt(r)-1|<=C|w| on |w|<=1, uniformly in v. Thus the small-mark
Hellinger integrand is bounded by C|w|^2. For |w|>1,
(sqrt(r)-1)^2<=2(r+1). In the receiver region |v+w|<=|v|/2, the
stable mark density divided by g(v) is uniformly bounded and
integrability of g pays the receiving integral. On the complement,
g(v+w)/g(v)<=C. Bounded v is immediate. This proves a uniform
finite Hellinger rate on ALL starting velocities and positions.

No lower moment of the initial receiver, source-receiver symmetry,
or compact velocity set is used in this estimate.

## 2. The square-root drift has the correct compensation

The complete same-start likelihood is

    L_t=g(V_t)/g(v) exp(-int_s^t L_q g/g).

Its nonnegative local martingale is bounded for each fixed initial v
on a finite horizon, so it is a true likelihood. Applying the original
jump formula to its square root yields

    L_q sqrt(g)/sqrt(g)-(1/2)L_q g/g
       =-(1/2) int (sqrt(r)-1)^2 q nu.

The first-order compensated terms cancel because
grad sqrt(g)/sqrt(g)=(1/2)grad g/g. The remaining small integrand is
absolutely integrable, and the full large tail has just been paid.
Hence no canonical drift is missing. Bounded localization justifies
the expectation identity for A(t)=E sqrt(L_t), and the uniform rate
gives A'>=-(C/2)A and A(s+h)>=exp(-Ch/2).

With total variation defined as supremum over events,

    TV=(1/2)E|L-1|
       <=(1/2)sqrt((2-2A)(2+2A))=sqrt(1-A^2).

Therefore TV<=sqrt(1-exp(-Ch))<=sqrt(Ch), on the whole path
sigma field. The same bound for a common initial mixture follows
by integrating the conditional path kernels; it is not an estimate
between different initial eta and r laws.

## 3. Finite reset removal is an exact operator removal

The natural constant eta reset is an existing positive finite-rate
channel. Removing the COMPLETE operator, including its loss term and
the corresponding drift correction if compensated notation is used,
leaves a genuine conservative residual process in the constructed
classical setting. Couple it with the complete natural process until
the first independent rate-a_* reset. Their whole-path laws differ
with probability at most 1-exp(-a_*h), yielding GHC11 by the triangle
inequality.

The residual is not asserted increment-even. All other jumps remain,
and the comparison does not authorize replacing a last-reset parent
by another prior. Those scope statements are necessary and retained.

## 4. A useful directly checked truncation specialization

The proof of the Hellinger comparison uses no positive lower bound
outside the marks actually kept. Consequently the same calculation
for an original even row q 1_(|w|<=r), 0<r<=1, gives

    H_r<=C int_(|w|<=r)|w|^2 nu(dw)=C r^(2-sigma),
    TV(P_r^g,P_r)<=sqrt(C h r^(2-sigma)).

Here P_r^g is the EXACT ground transform of that truncated original
law. Its drift is the canonical truncated drift, not the full drift
left behind after deleting uncompensated marks incorrectly. This
specialization is a direct check by the reviewer, not a new claim in
the frozen GHC statement. It removes the natural drift by an actual
strong path comparison, but comparison with a ballistic fan still
requires a separate Borel-occupation argument. Small path displacement
or a weak limit alone does not supply that argument.

No gap was found in GHC's displayed constants, whole-path likelihood,
drift accounting, or finite reset deletion. The exact target remains
open.
