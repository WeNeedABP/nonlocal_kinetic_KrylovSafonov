# Ellipticity does not bound angular-plus-Hilbert window complexity

Date: 2026-10-28. Author: /root.
Status: exact coefficient construction and algebraic proof; independent audit requested.
This is NOT a counterexample solution to the unrestricted Holder target.

## HCO1. One-window obstruction, including both free additive references

Put sigma=2s, omega=|S^(d-1)|, a0=(lambda+Lambda)/2 and
c=(Lambda-lambda)/2>0. Fix a logarithmic interval J of length L>0.
For every power of two N there is a Borel, even, uniformly elliptic
multiplier k(z,w), independent of physical time and increment angle,
with the following property.

Suppose, on J, it has an approximation

    k(z,w)=A(z,w/|w|)+d(w)+<b(z),C(w)>_H+e(z,w),       (HCO1.1)

where H is any real separable Hilbert space, b and C are strongly
measurable, A,d,e are jointly measurable in their stated variables, ||b||<=M_b,
||C||<=M_C, R=M_b M_C, A is any bounded angular field independent
of increment radius, and d is any bounded common increment field
independent of the phase base z. No bounds on A or d are charged.
If the average row error on a specified phase cube P satisfies

    integral_P integral_(log|w| in J) |e(z,w)|^2 dmu_log(w)
                           dz/|P| <= B,              (HCO1.2)

then necessarily

    c <= R/sqrt(N) + sqrt(B/(omega L)).               (HCO1.3)

The stronger essential-supremum row budget in AWH implies (HCO1.2).
Time-dependent reference fields and factors give the same conclusion
at each good time. The bound therefore applies to window-dependent
choices too. A is allowed to vary arbitrarily with all phase variables;
only its lack of radial dependence is used.

## HCO2. Balanced matrix and measurable coefficient

Let H_N be a Sylvester Hadamard matrix: H_1=(1) and
H_(2N)=[[H_N,H_N],[H_N,-H_N]]. Thus H_N H_N^T=N Id.
Define the 2N by 2N sign matrix

    S_N=[[H_N,-H_N],[-H_N,H_N]].

Every row sum and every column sum is zero. Its squared Frobenius norm
is (2N)^2, and its operator norm is 2 sqrt(N). These follow either
from the displayed blocks or from S_N=([[1,-1],[-1,1]]) tensor H_N.

Partition a phase cube P compactly contained in B1 times B1 into 2N
equal positive-measure Borel groups P_i, and partition J into 2N
equal log intervals J_j. Set

    k(z,w)=a0+c (S_N)_(ij),  z in P_i, log|w| in J_j,

and k=a0 elsewhere. Endpoints may be assigned either adjacent value.
Then k is Borel and even and lies in [lambda,Lambda] everywhere.
Thus K(t,x,v,v+w)=k(x,v,w)|w|^(-d-sigma) meets exactly the target
coefficient conditions. No solution has been asserted.

## HCO3. Averaging preserves the factor bound

Average (HCO1.1) over P_i with normalized phase measure and over
J_j times the sphere with normalized log-polar measure. Denote the
averaged error by E_ij. The angular term becomes a row constant a_i;
the common increment term becomes a column constant d_j. The Hilbert
term factors as

    Q_ij=<b_i,C_j>,    ||b_i||<=M_b, ||C_j||<=M_C,

by Bochner integration and the shared increment-factor condition.
The factors may have no pointwise regularity. Thus

    a0+c S_ij=a_i+d_j+Q_ij+E_ij.                      (HCO3.1)

Jensen and (HCO1.2), with m=2N and W=omega L, give

    ||E||_F^2 <= m^2 B/W.                            (HCO3.2)

Indeed the uniform average of the m^2 cellwise error integrals is
the normalized phase/log-polar average of |e|^2, at most B/W.

Since S has zero row and column sums, pairing (HCO3.1) with S
annihilates a0, a_i and d_j:

    c m^2=<S,Q>+<S,E>.                               (HCO3.3)

The finite matrix Q has nuclear norm at most m R. To check this in an
arbitrary Hilbert space, let B:H->R^m and C:H->R^m be the finite-row
operators with rows b_i and C_j. Then Q=BC^*, and the trace-class
product bound gives

    ||Q||_* <= ||B||_HS ||C||_HS <= m M_b M_C=mR.

Consequently

    |<S,Q>| <= ||S||_op ||Q||_* <= 2 sqrt(N) m R,
    |<S,E>| <= ||S||_F ||E||_F <= m^2 sqrt(B/W).

Divide (HCO3.3) by m^2=4N^2 to obtain (HCO1.3).
The nuclear-norm step can equivalently be checked by a singular-value
decomposition of the finite matrix S and Cauchy--Schwarz; it does not
require finite-dimensional H.

In particular, if B/(omega L)<c^2, the required factor norm grows at
least as sqrt(N). Arbitrarily fine radial subdivisions and arbitrary
measurable phase dependence are permitted by the original hypotheses.

## HCO4. One fixed kernel with maximal asymptotic obstruction

The one-window examples can be put into ONE multiplier at all small
increments, without changing lambda or Lambda. This avoids conflating
a sequence of coefficients with a single coefficient property.

Let the disjoint intervals I_n have length n and tile the negative
log axis, for example

    I_n=[-n(n+1)/2,-n(n-1)/2),   n>=1.

Within I_n, repeat a pattern of log period p_n=1/n. Each period is
subdivided into 2N_n equal cells and uses S_(N_n), with N_n=2^n.
At this n use any equal partition of the SAME phase cube P into
2N_n groups. The base partitions need not be nested. Set k=a0+cS
on these phase/log cells and k=a0 outside P or for log|w|>=0.
The countable construction remains Borel, even and uniformly elliptic.

Fix L>0 and finite R. On a length-L window inside I_n starting at a
period boundary, retain its first M_n=floor(L/p_n) complete periods.
They form a subwindow of length L_n'=M_n p_n -> L as n->infinity,
with n>L. Suppose (HCO1.1) has total averaged square error B on the
length-L window. Repeating HCO3 after averaging each column over
all M_n copies of its cell preserves row constants, column constants,
and the shared Hilbert factor bound. Error on the retained subwindow
is at most B. Therefore

    B >= omega L_n' (c-R/sqrt(N_n))_+^2.              (HCO4.1)

If the SAME fixed norm bound R and square budget B are available on
EVERY small-increment window of length L, then passing n->infinity yields

    B >= omega L c^2.                                (HCO4.2)

This is sharp for the averaged error: take A=a0, d=0 and zero Hilbert
term. Every row inside P then has squared error omega L c^2 exactly.
Thus on this fixed multiplier, a bounded Hilbert factor plus completely
free angular and common-increment fields cannot improve the worst-window
average error below the trivial constant approximation.

The result excludes no specific existential theorem length unless that
length satisfies B<omega L c^2. In particular we do NOT infer failure
of AWH at an unspecified sufficient length or for every choice of its
parameters. We prove the explicit necessary condition (HCO4.2).

## HCO5. Research implication and what remains unproved

Uniform ellipticity gives amplitude control but allows arbitrarily high
base/radius interaction complexity. Any argument claiming a structural
angular-plus-Hilbert decomposition with error o(L) on long log windows
is contradicted by HCO4, even if a separate arbitrary deterministic
increment baseline is free. Adding the angular coordinate does not
remove this issue.

This does not decide whether a sharp-failure-selected ACTUAL path law
can encounter such complexity persistently. Path-weighted approximation,
entropy constraints from near-binary defects, or a completely different
mechanism could still exclude the limiting label. The proof produces no
bounded classical solution violating Holder regularity.

