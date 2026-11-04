# Independent audit of retained-cosh contact coercivity

Date: 2026-11-04. Auditor: /root/core_response.
Source: regularization_retained_cosh_contact_coercivity.md (RCGC).
Frozen source: 40eacd41743a1a115094eed0c5b3c0dfed832ebc.
Verdict: **NO_GAP_FOUND** for the stated deterministic contact estimates.
The global contact geometry and target remain unresolved.

## A1. Literal original-row inequality

At a global velocity maximum of -log u-P, quadratic upper support
for P gives the two exponential receiving lower bounds. Their paired
sum is e^(-b|w|^2)cosh(p.w). The exact decomposition
\[
e^{-b|w|^2}\cosh(p\cdot w)-1
=e^{-b|w|^2}(\cosh(p\cdot w)-1)-(1-e^{-b|w|^2})
\]
has two nonnegative pieces. Applying lambda to the first and Lambda
to the second, then scaling y=sqrt(b)w, gives RCGC3 with its displayed
prefactor b^(sigma/2). This is valid for every original even row;
no common-row replacement is involved.

The native sign is also correct: (T+L)u<=g implies
T(-log u)>=Lu/u-g/u. All uses remain within the inherited receiving
and essential-source contact interfaces.

## A2. Size of the retained term

The bound cosh(a y_1)-1>=a^2y_1^2/2 proves the quadratic estimate.
On B((a/2)e_1,1/4), completing the square gives
-|y|^2+a y_1=a^2/4-|y-(a/2)e_1|^2.
For a>=4 the stable weight is bounded below by c a^(-d-sigma)
and cosh(a y_1)-1>=c e^(a y_1). This proves the sharper large-a
bound. Combining it with the small-a bound yields
H(a)>=c(e^(a^2/8)-1) with one structural c.

For P=b|v-c|^2 the argument is a=2sqrt(s), s=b|v-c|^2.
The factor exp(s/2) is therefore correct. For two coordinates,
convexity of the exponential gives the pair exp(s/4) bound.

## A3. Combination with JCR

For the positive sum Z=u_0+u_1, hold the other coordinate fixed and
apply the one-source contact inequality to Z itself as a function
of v_i. Its velocity generator equals L_i u_i, so there is no missing
u_i/Z factor. The sum of the independent marginal generators equals
the generator value of JCR's coupled construction on this additive Z.
Averaging the two lower estimates therefore retains fixed positive
fractions of both the cosh contribution and the common-receiver gain.
It does not double-count a coefficient budget.

## A4. Natural-scale transport algebra

Expanding IPC2 with E=s/B, |Q|<=sqrt(2E), and |W|<=2A+|Q| gives
\[
|TP_v|\le C R^{-\sigma/(1+\sigma)}
 [A^2\sqrt{Bs}+As+B^{-1/2}s^{3/2}].
\]
The displayed spatial derivative bound follows directly from
TR=R^(1/(1+sigma))W_parallel.
Dividing the legitimate contact inequality by
B^(sigma/2)R^(-sigma/(1+sigma)) gives RCGC12 with precisely the
powers of B listed in K. The elementary exponential domination
(1+s)^(3/2)<=C e^(s/8) then proves s<=C+8log(CK).

This displacement estimate is conditional on the actual source and
time terms used to define J. It cannot be applied at an ordered
spatial boundary where the requisite transport derivative is missing.
The note correctly retains that qualification.

Finally, when B~(log A)/A^2, the favorable prefactor is
A^(-sigma)(log A)^(sigma/2), while the leading moving-center term is
A sqrt(log A) sqrt(s). The stated activation-scale warning is
necessary and correct. No large-parameter closure is inferred merely
from the existence of an exponential in s.
