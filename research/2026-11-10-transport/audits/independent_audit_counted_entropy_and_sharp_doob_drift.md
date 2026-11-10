# Independent audit of counted entropy and sharp actual Doob field drift

Date: 2026-11-10 UTC. Auditor: /root/repository_recovery.
Verdict: **NO_GAP_FOUND in the stated auxiliary scope.**

Audited source:
notes/counted_entropy_even_receiving_bound_and_sharp_doob_drift.md,
exact Git blob 29007ef3adf3fde811316d60c5235b257d13a6de.

The source was read completely. The counted original-law identities,
the even receiving bound, the endpoint likelihood calculation and the
same-optional-sum transfer have been independently reconstructed.
The conclusion concerns the specified stopped native classical field,
on the natural or one fixed fast Student transform. It is not a
copied-posterior estimate or a target solution.

This audit is preserved directly through GitHub while the local
executor is unavailable. No local execution or numerical test is
claimed.

## 1. Exact input and fixed classical interpretation

NCE3 is supported by the following same-law statements:

- CWF3 gives the unweighted stopped clipped fidelity and curvature.
- CWF10--12 give count-weighted clipped curvature, old variation and
  the supremum of count-weighted live error.
- CWF5 is the full unweighted selected receiving deficit.
- The original selected intensity g(V) is bounded, so all finite count
  moments are available without asserting original count independence.
- DCF Section 7 extends these count inputs to each fixed fast Student
  source using its bounded original g and the same full original
  receiving deficit.

All counts include a designated jump that causes the original exit.
All clipped receiving values use that actual receiver, even outside
the original box. The stopped field and count do not restart.

At fixed classical j, the clipped field is bounded and globally
velocity Lipschitz, although it need not be C2 at the clipping corners.
Its jump-square rate has a finite fixed-j bound from the original
stable upper row. This is enough for localized entropy martingales
and, when desired, square-integrability of the bounded-count
stochastic integrals. The final estimates use NCE3, not that
fixed-j derivative bound. A uniform derivative estimate is neither
assumed nor produced.

The original predictable clipped finite variation is continuous.
Thus every jump of F is an actual receiving jump and is also a
jump of its martingale part. Left and right count/weight versions
agree against dt and against that continuous variation.

## 2. The regularized entropy and exact count product

For the source's negative entropy,

    psi_epsilon'(s)=log[(s+epsilon)/(1+epsilon)],
    psi_epsilon''(s)=1/(s+epsilon),

on [0,1]. Therefore

    -L_epsilon s<=psi_epsilon(s)<=0,
    |psi_epsilon'|<=L_epsilon.

Taylor's integral formula gives

    B_epsilon(s,t)
      >=(t-s)^2/[2(max(s,t)+epsilon)]
      >=(t-s)^2/[2(s+t+epsilon)].

Binary affinity is essential: G=I+(1-2I)F, so both its finite
variation and its actual jumps are obtained by multiplying those of
F by the fixed sign 1-2I.

For A=1+N^tau, at a selected event the exact product increment is

    Delta[A psi(G)]
       =A_pre Delta[psi(G)]+psi(G_post).

Indeed the terms from psi(G_pre) Delta N and
Delta N Delta[psi(G)] combine to the POSTvalue. There is no extra
source-count multiplier on that last expression. For a nonselected
physical jump only the first term is present.

After the ordinary convex semimartingale formula and compensation,
this gives exactly NCE6, including the selected receiving term
with its displayed plus sign. Moving terms to bound the
nonnegative Bregman integral gives

    energy + continuous_convexity
       = terminal - initial - old_drift - selected_receiving.

The terminal expression E[A_T psi(G_T)] is nonpositive. The
negative initial term is bounded by L_epsilon E G_0. The old
signed drift is bounded by
L_epsilon E int A_- d|B^F|. Finally,

    -E int J psi(G_y) <= L_epsilon E int J G_y.

This receiving term is a cost for the chosen negative entropy,
and it is paid by the precise unweighted receiving deficit in
NCE3. The source does not accidentally discard it. Any continuous
martingale convexity term is nonnegative and can be dropped only
from the left of this upper-bound inequality.

These signs prove NCE7 with an absorbed factor two. The alternate
nonnegative entropy stated in the source is also consistent: its
terminal term is paid by E[A_T G_T], and its positive selected
receiving term is favorable after subtraction.

Localization can be removed with the usual inequality orientation:
the nonnegative entropy terms pass by Fatou, and NCE3 bounds the
remaining signed quantities. At fixed j the globally bounded
clipped field and finite count moments also justify the displayed
expectations directly after the standard clock localization.

## 3. Original even pairing pays the second factor

For H(w)=min(|w|^2,1),

    int H(w)q(w)nu(dw)<infinity

at every allowed order. Both H and the ORIGINAL incoming row are
even. At one fixed incoming state and one fixed tag,

    int Hq G(v+w)dnu
       =G(v) int Hq dnu
          +(1/2)int Hq delta_w^2 G(v)dnu.

Since delta_w^2 G=(1-2I)delta_w^2 f and H<=1,

    int Hq G(v+w)dnu
       <=C G(v)+C A_f(v).

This verifies NCE9. It does not replace q(v,w) by a receiving-state
coefficient and does not infer source-receiver symmetry.

For every fixed bounded Lipschitz b,

    |b(v+w)-b(v)|^2<=C_b H(w).

Combining the departure, receiving and epsilon terms under the
same original count-weighted path-time-mark measure gives

    F_epsilon(b)<=C_b(D+epsilon).

The large-mark part is included because H=1 there. The proof uses
the original stable upper bound and absolute centered curvature;
it needs no transformed-tail upper bound and no fourth moment.

Cauchy--Schwarz with the deficit-weighted entropy energy from
Section 2 now gives

    E int A int |Delta b||Delta f|q dnu dt
       <=C_b sqrt[D(D+epsilon)L_epsilon].

Taking epsilon=D gives the stated D sqrt(log(e/D)) rate. At D=0
one first fixes epsilon>0; the nonnegative entropy energy is zero,
so the response vanishes without dividing by D.

This is an integrated dynamic estimate. No pointwise bound of a
general odd first-difference response by centered curvature is
used. Such a replacement would not follow from NCE9.

## 4. The actual changed drift and the endpoint cancellation

For natural g, GSR gives the exact product-start density. For one
fixed faster Student g, FGT gives the same formula using only the
lower potential bound:

    Z_t=g(V_t)/a_0 * exp[-int_0^t V_g],
    0<Z_t<=B_(T,g).

The normalizer a_0 is fixed and positive, and the initial product
tilt preserves the specified spatial/tag birth masses. A global
upper bound on V_g is unnecessary.

Before the original exit, the full new selected count and the
original stopped count are the same path record. The mixture obeys

    W_h(t-)<=1+N_(t-)/a<=C_a A_(t-)

uniformly in 0<h<=1/2. The same assertion for a prescribed varying
age is a pointwise bound on an adapted nonnegative work weight;
it does not differentiate the varying-age population.

The Girsanov drift of the SAME stopped clipped field is

    dB^(F,g)=dB^F
        +1_(t<=tau) Gamma_q(g,f)/g(V_t) dt.

This follows from its predictable jump covariation with the density
martingale. The small-mark product is absolutely integrable at
fixed j because g and f are velocity Lipschitz; the whole large
tail is integrable because both are bounded. The old clipping
variation remains in B^F. The complete jump covariation accounts
for its change, so no extra clipping reaction is omitted.

For its absolute expectation one must use the current-time
conditional density, rather than first discarding the endpoint
g(V_t) in a whole-path upper bound. Tonelli and the density
martingale give

    E^g int W_h |Gamma_q(g,f)|/g(V_t) dt
      = E int Z_t W_h |Gamma_q(g,f)|/g(V_t) dt
      <=C_(T,g) E int A_t |Gamma_q(g,f)| dt.

The endpoint cancels exactly. Section 3 bounds the last integral
by the stated entropy response. The old variation transfers
separately using the bounded whole-path density and NCE3. This
proves NCE17--18.

The same calculation is valid for each fixed fast g. Its
transformed large-mark rate may be unbounded; neither the original
response estimate nor the endpoint cancellation assumes otherwise.
The constants may depend on the fixed weight, its source rate and
its normalizer. There is no acceleration-uniform claim.

## 5. Same optional sum, then actual new compensation

The optional observable

    J_epsilon=sum_(0<t<=T)
        A_(t-) |Delta F_t|^2/(G_(t-)+G_t+epsilon)

uses the literal stopped receiving value. Original compensation
identifies its expectation with NCE7. In particular a selected
event that causes the exit remains present, weighted by its
PREcount. No postexit field jump is added, because F is stopped.

The complete nonnegative observable transfers under the bounded
density at T:

    E^g J_epsilon<=B_(T,g) E J_epsilon.

Only after this transfer is it compensated under the actual new
law. Its jump row is

    q(t,x,v,w) g(v+w)/g(v) nu(dw).

Finally W_h<=C_a A on the predictable pre-exit record gives NCE20.
This is precisely the new relative jump energy, including every
odd and large-mark effect. It is not an identification of old and
new predictable compensators.

Nonnegative compensation is legitimate before separate
integrability of the new rate is known. The transferred finite
optional expectation then proves the required integrated
integrability. This is especially relevant for a fast g.

The sharper O(D) unweighted actual bracket is consistent with
NCJ. Its count-square product proof also extends under the fixed
fast-weight NCE3 inputs: apply the product identity to A G^2,
discard only the favorable selected POSTsquare, and transfer
the resulting same optional jump-square sum. NCE20 is a distinct
deficit-sensitive estimate, not a replacement for that unweighted
rate.

## 6. Exits, parameters and conclusion

All work estimates are for the original stopped field through
its true exit, including the exit jump. Neither bounded likelihood
nor the relative entropy calculation gives small un-stopped
variation after that exit. A separate bounded-fidelity continuation
error is handled by the inherited count/exit estimates when needed.

At fixed alpha, take a fixed positive epsilon and remove the
classical approximation and true-exit errors. For the final native
rate one may choose epsilon=alpha in this fixed-alpha calculation,
then let j tend to infinity. This gives

    C_(T,g) alpha sqrt(log(e/alpha))

with the stated uniformity in mixture age. No singular entropy
limit is interchanged with the classical limit. A varying source
age or independent copy still has its own source/age/copy
derivatives, which the work inequalities do not delete.

No gap was found in NCE's stated estimates. They sharpen the
actual ground-state field drift and give actual relative jump
energy. They do not replace a copied posterior by the native
deficit, pay the original even-row covariance, identify a literal
normal-field trace, or resolve the unrestricted target.

## Exact evidence

The following exact source statements were used or reread:

- NCE: 29007ef3adf3fde811316d60c5235b257d13a6de.
- CWF: 41e902b8db9f8a77f6255e2abbb16c97e4156c9e,
  especially CWF3--5 and CWF9--13.
- NCJ: 224316496e8306991e45c30dd9b261adbc79bb2b,
  including its complete optional-transfer and stopped-drift proof.
- CFL: 78b977763852b4f062973019e640907d09d831bd,
  for the precise full clipped-curvature and receiving convention.
- EMR: badd6e46f0e7380cf14d952d7efcbc87311aee0f,
  especially its complete regularized entropy derivation EMR5--8.
- GSR: 3e8d0d10144da0b1b380ba4f0c4e7e58f1cf2cf4,
  especially the exact product-start endpoint density.
- FGT: fae39520f1f63fe17a4e092914784ccfa9e8b9be,
  especially its lower potential, bounded likelihood and full
  transformed kernel.
- DCF: 8fcbbfec4c3cc6521ca3dd6c6aede7837c5d5002,
  read completely in the preceding current-window trace test;
  Section 7 is the explicit fixed-fast-weight count extension.

The underlying CPB/CBRF hypotheses remain inherited inputs,
with the exact versions identified in these sources. This audit
does not reclassify their scope or the unresolved communication
problem.
