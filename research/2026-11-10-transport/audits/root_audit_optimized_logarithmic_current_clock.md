# Independent audit of the optimized logarithmic current criterion

Date: 2026-11-10 UTC. Auditor: /root.
Verdict: **NO_GAP_FOUND in the conditional implication and optimization**.
The heterogeneous-current hypothesis itself remains unproved.

Exact source:
../notes/subcritical_logarithmic_clock_and_optimized_native_floor.md,
blob c803b5d3eb2d358bc4b5345ff21143fd3bada4ed (CGO).

The complete source was read and checked against the exact CGD and
BRCI formulas. I independently reconstructed the fine-face calculation,
the measure Gronwall weights, the horizon-clock tightness argument, and
the optimization. The half-power schedule was proposed by /root and the
source author independently developed and checked the full statement.

## 1. The inherited native terms and the improved floor

CGD11 leaves exactly the heterogeneous sender minus half of the common
concavity defect. Its fixed-age source, smooth reference motion, actual
field variation, and full jump cross have already been handled. CGO
does not conceal another part of this residual in its positive error
measure.

With eta=sqrt(alpha), the two main native costs are both
alpha^(p/2):
alpha eta^(p-2) and sqrt(alpha)eta^(p-1).
The NMS contribution has exponent (p+1)/2 and only a subpower
logarithmic factor, so it is smaller.

At tau_f=exp(-c_f/sqrt(alpha)), the exact CBF range holds because
alpha log(1/tau_f)=c_f sqrt(alpha). Its averaged immutable Brier
face is O(sqrt(alpha)); the same-law own-field correction is O(alpha).
The BRP power comparison, its bounded reference factor, fixed total
mass, and Jensen give a fine potential O(alpha^(p/2)).
This verifies CGO6--8 without extending CBF beyond its proved range.

The less fine floor retains the same leading native error as the
earlier exp(-c/alpha) choice. It therefore permits a smaller comparison
amplification without losing a useful face bound.

## 2. Exact amplification, including extra errors

Let ell(tau)=log(e tau_*/tau). The positive clock integral is exactly

int_(tau_f)^L [tau ell(tau)]^(-1) dtau
 =log ell(tau_f)-log ell(L).

On the fixed L-strip this equals half of log(1/alpha) plus a uniform
bounded remainder. Thus a coefficient kappa produces the complete
worst-case factor C alpha^(-kappa/2).

Applying the measure version of Gronwall to the inherited upper
comparison gives CGO12. Integrating its nonnegative terms over L
is legitimate. The native face and error then contribute
C alpha^((p-kappa)/2), which vanishes when kappa<p.
The additional current error requires its separately stated payment;
mere unweighted o(1) mass would not be enough at the worst fine face.

The sharper error condition CGO13a is also correct. An error inserted
at an intermediate tau is amplified by at most C ell(tau)^kappa,
since ell(L) stays uniformly away from zero and the remaining
integrated clock is bounded. The unweighted
o(alpha^(kappa/2)) hypothesis implies this weighted condition.
An error away from zero age only needs vanishing mass. No such
localization is assumed for the established native error.

The conclusion is explicitly conditional on the SAME actual current,
potential exponent, regularizer, source, and limiting family. If a
current bound were proved only for another p, choosing p>kappa would
not be justified. CGO retains this qualification.

## 3. Tightness of the remaining horizon clock is sufficient

BRP bounds the potential by a fixed constant times total population
mass. At the coarse face that mass is uniformly bounded; hence
0<=E_L(L)<=C_E. Its averaged coarse mass remains at least c_E>0.

For fixed K, restrict the already established inequalities to
{L:int A_L<=K}. On this set the Gronwall factor has the additional
fixed bound exp(K). All fine and error integrals over this set are
bounded by their nonnegative integrals over the entire strip, so
no decorrelation or uniform pointwise fine bound is required.

The remaining horizon set contributes at most C_E times its
Lebesgue measure to the coarse face. Uniform tightness of int A_L
therefore makes it negligible after first taking alpha to zero
at fixed K and then K to infinity. This proves CGO14--15.

In particular a uniform L1 bound on the total A-clock suffices.
An exponential moment of that clock is not needed. This argument
uses only the uniform coarse upper bound and averaged positive
coarse mass; it does not assume a pointwise coarse lower bound.
It also does not modify the physical prior or choose a new
posterior after selecting the good horizons.

## 4. The claimed schedule optimization is exact

For tau_f=exp(-c_f alpha^(-r)) and eta=alpha^k, the available
leading exponent is

gamma=min{rp,kp,1-k(2-p),1/2-k(1-p)}.

The omitted BV exponent is one half larger than the last term,
with a subpower multiplier. The own-field fine correction
alpha^p is no worse than alpha^(rp) for r<=1.

For k<=1/2 the three-way minimum of the eta-dependent terms is kp.
For k>=1/2 it is at most 1-k(2-p), which decreases from p/2.
All three terms meet at k=1/2. Therefore the largest possible
gamma at fixed r is min(rp,p/2).

After subtracting the clock loss kappa r, the result increases
up to r=1/2 when kappa<p and decreases thereafter, except for
the permitted flat case kappa=0. The optimum is precisely
(p-kappa)/2 at r=k=1/2. If kappa>=p, gamma<=rp rules out a
positive power from these displayed estimates alone.

This is optimality of the stated estimates and schedules, not a
theorem that every possible potential or endpoint argument fails.

## 5. Order and remaining obligation

The fixed potential parameters and source geometry are selected first.
At each alpha the regularizer and positive copy floor are fixed before
the original classical and true-exit errors are removed. Thus the
diverging alpha^(-kappa/2) factor does not multiply an unremoved
classical error. No quantitative choice of j(alpha) is assumed.

The new sufficient condition is weaker than a uniformly bounded
whole comparison clock: a coefficient kappa<p in
1/[tau log(e tau_*/tau)], a remaining clock uniformly tight in the
focal horizon, and the stated amplified extra-error payment suffice.

No estimate of that form has been proved for the actual heterogeneous
sender. The conditional contradiction does not constitute a proof
of the authoritative Hölder target. It supplies a more precise next
inequality to try.

Exact inherited sources:
CGD339b9379c796492031a1436546be9062e866fc4d, audit
185752ba1ffbb634798906207515c049f4d294a7;
BRCIf2cdcb0798bb547a06b8761f67ddaaaa61b6386a, audit
55493b9f4c43dde9735a3b2ef4f8070ebe8767f8;
CBF938529b7a5bb5f0cd8a5a514b8c591de0e652fa2;
BRPeac97c5503aef4ae3a4c8e34e9c179c865c9896e.

Written through the functioning GitHub connector after the local
executor outage. No numerical computation is claimed.
