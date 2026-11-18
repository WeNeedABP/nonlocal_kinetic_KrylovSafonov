# Independent audit of SKR28: relative stable-kernel cell current

Date: 2026-11-18 UTC. Auditor: /root/receiving_exit.
Source audited: notes/product_stable_kernel_relative_derivatives_and_cell_current.md,
SKR28 v2, blob d6d1362764f835a282ded962c6af64925e17fe31.
Verdict: **NO_GAP_FOUND in the stated source-dependent auxiliary theorem
and combined full-annulus current scope.** The signed binary current
needed for the original research target remains unproved.

## 1. Primary theorem and exact auxiliary-kernel match

I independently opened the primary source:
Haojie Hou and Xicheng Zhang, Heat kernel estimates for nonlocal kinetic
operators, arXiv:2410.18614v2,
https://arxiv.org/html/2410.18614v2 .
Theorem 1.1, equations (1.13)--(1.14), has the same positive profile in
its lower density bound and every fixed mixed-derivative upper bound.
The autonomous constant isotropic amplitude is within its hypotheses.
The theorem is not a phase-dependent measurable-row heat-kernel result.

I separately read FRA3.1--3.4 at the exact inherited source. Its second
factor has multiplier exp[-(lambda/4)int_0^h|eta-r xi|^sigma dr].
The cited kinetic stable law has the plus sign after reversing the
deterministic integration variable; reflection in x gives exactly the
FRA factor. Fixed amplitude normalizations change only structural
constants. There is no time-dependent coefficient theorem being
silently invoked.

## 2. Relative derivatives and shifts

At fixed derivative order, dividing the matching upper and lower
profiles gives the stated pointwise derivative/density estimate.
The kinetic spatial scale is h^(1+1/sigma); thus the factor h in
D_a(h)=(-b_a h,I) leaves one h^(-1/sigma) per directional derivative.
Since 0<=b_a<=1, this is uniform as the first leg collapses. Arbitrary
products of the declared directions follow by expanding mixed
derivatives. No bound uniform in derivative order is inferred.

The first-leg factor is a probability convolution. Integrating the
absolute second-factor derivative bound against that SAME measure
proves the relative derivative estimate for the complete kernel.
This argument does not need a density of the first-leg factor.

For the profile translation ratio, both the norm and
inf_(s in [0,1])|x-sv| have a fixed Lipschitz constant. The two decay
powers add to (1+beta)+(beta-1)=2beta. Hence M=2(d+sigma) is a valid
polynomial exponent. The same probability convolution preserves this
pointwise ratio. Applying the derivative bound at the translated
point proves SKR3. Multiplication by the actual nonnegative beta_i
and integration over the unchanged latent populations proves SKR4,
with exactly W_beta=sum int beta_i P_i.

This is a genuine improvement over a Gaussian-mixture absolute
moment argument on this specific stable auxiliary kernel. It is
not a statement about arbitrary Gaussian observers or an arbitrary
free-chart injection whose normalized spatial component can be t/h.

## 3. Cell cancellation and inner marks

For small eta=kappa_h|w|, the derivative of the paired increment is
bounded by a second derivative along the segment from -w to w.
The relative translation ratio is bounded there. For eta>1, the
two first derivatives at the receivers are controlled using the
polynomial shift bound. This proves

    |grad_w delta_w^2 K|<=C kappa_h
                         min(eta,1)(1+eta)^M K.

The nu-weighted sender cell mean cancels the constant representative
kernel exactly before an absolute value is taken. The relative
diameter epsilon then gives
C epsilon eta min(eta,1)(1+eta)^M K. The radial stable integrals are

    int_0^1 eta^(1-sigma)deta < infinity,
    int_1^B eta^(M-sigma)deta <=C B^(M+1-sigma).

The active error is therefore
C epsilon kappa_h^sigma B^(M+1-sigma) W_beta. The paired core Taylor
bound gives C tau kappa_h^sigma W_beta. Boundary-shell enlargements
change constants only. The source means remain fixed over the declared
h range, with the whole-cell mask acting solely in the mark feature.

## 4. Outer degree-one risk current

I reconstructed the large-mark argument independently. If
N_i=A_i P_i and lambda/2<=A_i<=Lambda-lambda/2, concavity and degree-one
homogeneity give, for every positive receiving density vector Y,

    DR_p(Y).N >=R_p(N).

After shifting the true incoming terms, the one-mark current is
therefore bounded below by int[R_p(N)-DR_p(P).N]. With
Abar=u0 A0+u1 A1, division by R_p(P) gives exactly

    Abar[(A0 A1/Abar^2)^p-1]
                    -p(A0+A1-2Abar).

The logarithm of A0 A1/Abar^2 is uniformly bounded in absolute value
by the fixed positive contrast. The elementary exponential tangent
inequality therefore bounds this expression below by -Cp, uniformly
for 0<p<=1/2. The true receiving gain is kept. A baseline lambda/2,
rather than lambda, ensures the required strictly positive residual
interval; no zero residual is divided out.

Integration over outer marks gives the p B^(-sigma) term. This is
an integrated one-mark lower bound, not an absolute pointwise bound
on all shifted kernels over the stable tail.

## 5. Monotone CSP extension and full-mark legality

For the declared CSP repair, beta_i>=0 at the actual output and the
exact Euler defect gives

    0<=W_beta=E_CSP-int Delta<=E_CSP.

Thus the active/core estimates apply unchanged. The outer incoming
term is nonnegative and its sender loss is at most
(Lambda-lambda/2)W_beta. This proves the CSP tail term without a p
factor, as stated in v2. It uses no false homogeneity for CSP.

At every fixed mark the polynomial shift estimate makes its beta
pairing finite whenever W_beta is finite. The core and active errors
are absolutely integrable. The outer integrated current has an
integrable negative part by the preceding argument; its positive
part may have infinite integral for general input measures.
Consequently the combined full-annulus residual has a well-defined
extended lower bound. The note correctly distinguishes this from
subtracting two separately infinite currents.

## 6. Remaining interface

The result pays an observed same-law approximation error by the
actual risk, with no output floor and no reciprocal density-power
factor. It does not supply the finite-factor physical/copy signed
identity, justify replacing the original law, or pay an arbitrary
native receiving measure. Those are separate obligations.

Fixed deadline: 2026-11-18 04:39:15 UTC.
