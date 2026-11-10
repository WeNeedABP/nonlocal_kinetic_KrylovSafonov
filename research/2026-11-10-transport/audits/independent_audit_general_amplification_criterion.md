# Independent audit of the general amplification criterion

Date: 2026-11-10 UTC. Auditor: /root/old_prior_current.
Audited source: ../notes/integrated_fine_budget_and_general_amplification_criterion.md
Exact version 2 source blob: 369338011ea2f0a62edd4920776cbb9245f73264.

Verdict: **NO_GAP_FOUND in the abstract comparison theorem and its
conditional application to the stated native Brier family.**
The actual signed-current premise GAC8 is not proved by the source.

I read the complete exact source, reconstructed its deterministic floor
selection and measure comparison, and checked each logarithmic example.
The input LFB v2 has the separate matching audit
b069a51a5a4a321e86142537291e45ab49590912.

## 1. Fixed same-law input and nonnegative errors

The input is the fixed-h_0 native family of LFB v2. Its integrated fine
budget, floor-independent native error, positive coarse face and bounded
coarse mass are all stated on that same family. The observed birth
coordinate, true exit and actual live receiving field are retained.
GAC does not replace its potential by a frozen-prior calculation.

The remaining half common defect is inside H_B. The known fixed source
coefficient is a bounded nonnegative clock and can be absorbed together
with the remainder A. Adding this fixed clock does not change either the
bounded-clock or tight-clock hypothesis.

The extra error e and native error R are nonnegative finite measures.
This matters both for restriction to good horizons and for the upper
Gronwall comparison. GAC9 correctly pays the location of an extra error,
rather than only requiring its unweighted mass to vanish.

## 2. Amplification is finite on each positive floor

For fixed nonnegative locally integrable Gamma, the definition

    G(z)=exp int_(exp(-z))^(exp(-z_0)) Gamma(tau)dtau

gives a finite, continuous, nondecreasing function on every bounded z
interval, with G(z_0)=1. Local integrability suffices; no integrability
at tau=0 is assumed.

Because every horizon L exceeds tau_0, the exact Gamma amplification
from the floor exp(-z) to L is G(z). An error inserted at tau<=tau_0
is amplified by G(log(1/tau)); above tau_0 this factor is one.
The function mathcal G in GAC9 is therefore the correct weight.

With a bounded total nonnegative A-clock, every partial clock from a
higher floor to L is bounded as well. Its exponential contributes only
one fixed multiplicative constant. This justifies GAC12 on every floor
in the selected common interval.

## 3. The deterministic floor construction works for every fixed G

Let Z_cap=alpha^(-1/2) and let Z_cross be the first crossing of the
continuous function G at alpha^(-1/4), with infinity if no crossing occurs.
For small alpha the starting value G(z_0)=1 is below this threshold.

At Z_alpha=min(Z_cap,Z_cross), continuity and monotonicity give

    G(Z_alpha)<=alpha^(-1/4).

For every fixed K>z_0, G(K) is finite, so eventually the threshold exceeds
G(K) and Z_cap>K. Hence Z_alpha>K eventually. This proves Z_alpha tends
to infinity even for very rapidly growing G or for bounded G.

Also alpha^(-1/2)<=c_*/alpha eventually, and

    sqrt(alpha)G(Z_alpha)<=alpha^(1/4).

Thus the entire selected z interval is inside the established fine-budget
range and the FULL amplified native error vanishes. The construction
does not rely on an inverse function when G has flat pieces.

The floor exp(-Z_alpha) is a deterministic choice at fixed alpha,
before the classical/inner-cutoff/true-exit passage. All later averaged
floors lie above this same positive minimum. No trajectory-dependent
selection or unproved uniform j(alpha) rate enters.

## 4. Reciprocal-amplification averaging is exact

For H(Z)=int_(z_0)^Z 1/G(z)dz, the proposed measure

    dz/[H(Z_alpha)G(z)]

has total mass one. Apply it to the family of deterministic inequalities

    coarse <=C G(z) fine(z)
                 +C G(Z_alpha)sqrt(alpha)+C extra_error.

The fine term becomes

    C/H(Z_alpha) int_(z_0)^(Z_alpha) fine(z)dz
          <=C/H(Z_alpha),

by LFB's actual integrated budget. The native and extra errors are
independent of the averaged floor and keep their full displayed factors.
This yields GAC13.

If H(Z) tends to infinity, then H(Z_alpha) does too. Consequently all
terms vanish under GAC9. This contradicts the fixed positive coarse
face, exactly as claimed conditionally.

The fixed lower endpoint z_0 is important. The proof does not require
the fine risk at z_0, or at each individual scale, to vanish. It only
uses its finite total logarithmic-scale integral. Moving the lower
endpoint to a power of 1/alpha could remove the useful divergent part
of H for clocks with iterated logarithms; GAC does not do that.

## 5. The tight horizon-clock extension has one common good set

For each fixed K, the set

    {L:int_(tau_min)^L A_(alpha,L)<=K}

works for every averaged floor because A is nonnegative. On that set
the comparison constant is at most C exp(K). Restricting the fine and
error integrals only decreases their nonnegative whole-strip bounds.

On the complementary horizon set, the source's uniform coarse upper
bound gives at most C_B times its Lebesgue measure. This proves GAC15.
Uniform tightness makes that measure small after K tends to infinity.

The limit order is valid: first alpha tends to zero at fixed K, and then
K tends to infinity. No small-error term is multiplied by an uncontrolled
K(alpha), and no physical prior is conditioned on the good horizon set.

## 6. Logarithmic examples and their limits

For Gamma=kappa/[tau log(C_0/tau)], direct integration gives

    G(z)=constant [z+log C_0]^kappa.

For nonnegative kappa its reciprocal integral diverges exactly at
kappa<=1. At kappa=1 a power floor Z_alpha=alpha^(-r), r<1/2, has
native error O(alpha^(1/2-r)) and fine contribution O(1/log(1/alpha)).

Adding the next critical term

    1/[tau ell(tau) log ell(tau)]

adds log log ell to log G. Thus G is comparable to z log z and H
has divergent part log log Z. The power floor gives the stated
native error O(alpha^(1/2-r)log(1/alpha)), which vanishes.
The extra error still requires its G-weight; the example does not
replace GAC9 by mere unweighted convergence.

For any fixed finite depth, integration successively yields the product
of z and its first n-1 logarithms, and H's divergent part is the n-th
iterated logarithm. Choosing C_0 large makes all iterates positive.
A fixed power floor still dominates any finite product of logarithmic
factors in the native error. No uniformity in increasing depth is claimed.

For a generic positive C/tau clock, G grows exponentially in z and
the reciprocal integral is finite. The proof supplies no closing
criterion there. More generally it proves sufficiency of GAC7,
not necessity for all possible additional native information.

## 7. The scalar sharpness appendix is correctly fenced

When J=int_(z_0)^infinity 1/G is finite, choose a positive c<=1/4
small enough for the permitted scalar fine-budget constant and define

    E(tau)=c/G(log(1/tau))   for tau<=tau_0,
    E(tau)=c                for tau>=tau_0.

Since G'(z)=exp(-z) Gamma(exp(-z))G(z) almost everywhere,
the chain rule gives E'=Gamma E almost everywhere on every
positive-floor interval. Continuity at tau_0 follows from G(z_0)=1.
Thus this is an exact scalar comparison with zero errors and positive
coarse value.

Its fine integral is cJ. If one repeats the same example over a
horizon strip, the fixed strip length is absorbed into the choice
of c and the stated budget constant. The example can satisfy any
compatible specified numerical constants; the appendix correctly
does not assert this for an arbitrarily prescribed incompatible
coarse lower bound and fine budget.

For large z, monotonicity gives

    (z/2)/G(z) <=int_(z/2)^z 1/G(u)du.

The right side tends to zero by integrability. Hence z/G(z) tends
to zero, yielding both a pointwise C/z bound and o(alpha) at
z=c_*/alpha. This is stronger fine decay but still a positive
coarse scalar solution when the reciprocal integral converges.

The single-log threshold kappa>1 and the next-log threshold b>1
follow from the ordinary integrals of z^(-kappa) and
[z(log z)^b]^(-1). They are correct within this scalar information
class.

No actual kinetic row, product-born history, pointwise native PDE
or physical signed current is constructed by this example.
The appendix explicitly states that it is not a target counterexample.

## 8. Exact audit boundary and evidence

Established here is a comparison theorem using:

- one integrated logarithmic fine-risk budget;
- one floor-independent native error bound;
- a nonnegative clock with divergent reciprocal amplification integral;
- the exact amplification-weighted extra-error condition.

Applying it to the target remains conditional on GAC8 for the COMPLETE
actual current with its retained half defect. No source-to-occupation
covariance transfer, filtered ballistic cancellation, or rough coefficient
estimate is supplied by this abstract averaging argument.

Exact sources:

- GAC, 369338011ea2f0a62edd4920776cbb9245f73264.
- LFB v2, c70dd6a3dca90da8b3718f11048982872a779bbe; my matching audit
  b069a51a5a4a321e86142537291e45ab49590912.
- CGO, c803b5d3eb2d358bc4b5345ff21143fd3bada4ed.
- CGD, 339b9379c796492031a1436546be9062e866fc4d; my matching audit
  185752ba1ffbb634798906207515c049f4d294a7.
- BRCI, f2cdcb0798bb547a06b8761f67ddaaaa61b6386a; my matching audit
  55493b9f4c43dde9735a3b2ef4f8070ebe8767f8.

Performed analytically through the functioning GitHub connector during
the executor outage. No local numerical execution is claimed.
