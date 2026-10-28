# Conditional bounded-slope domination of the Hamiltonian defect

Date: 2026-10-28. Author: `/root/final_minty_audit`.
Status: auxiliary candidate with an explicit extra bounded-slope premise;
independent audit requested. It does not prove zero defect.

Retain PCD's convex C1 W2,1 potential, finite source q and nonnegative
defect `D=div(H C+)-H q`. Add, on an open buffered patch, the rank-one
representation

    A=D²U=rho [[a²,a],[a,1]],   rho>=0,   |a|<=M.

Then locally on a smaller patch

    0<=D<=C M MA_U,                                   (BSD1)

where MA_U is the Alexandrov Monge--Ampere measure and C is an absolute
mollifier-comparison constant. In particular D is singular with respect
to planar Lebesgue measure, since the ordinary density of MA_U is
`det D²U=0`. The bounded-slope premise is not supplied by bounded jumps:
the actual velocity, and hence a=c-b, need not be pointwise bounded.

To check the estimate, use the exact symmetrization in PCD3. Its
same-positive-sign part tends to zero by the convex C1 Morrey estimate.
For opposite signs a,a', its nonnegative pair contribution is bounded
by a constant times

    rho rho' |aa'| |a-a'|.

Writing x=|a|, y=|a'| gives `xy/(x+y)<=M/2`, and hence

    rho rho' |aa'| |a-a'|
       <= (M/2) rho rho' (a-a')²
        = (M/2) det(A+A').                            (BSD2)

The cases where a=0 contribute zero in this rank-one representation.
Take a second nonnegative smooth mollifier zeta_epsilon, supported in
a larger ball and bounded below on a still sufficiently large inner
ball. Its autocorrelation satisfies

    eta_epsilon(u-v)
      <= C integral zeta_epsilon(z-u) zeta_epsilon(z-v) dz.

This follows directly from scaling and the uniform positive overlap
of the inner balls when |u-v| is in the support of eta_epsilon.
Because det A=0 almost everywhere, bilinearity of the planar mixed
determinant gives

    integral integral zeta_epsilon(z-u) zeta_epsilon(z-v)
                      det(A(u)+A(v)) du dv
       =2 det(D²(U*zeta_epsilon)(z)).                 (BSD3)

For a nonnegative continuous compactly supported test chi, replace
chi(u) by its supremum on a ball of radius O(epsilon) about z in the
dominating integral. These supremum envelopes converge uniformly to
chi and have support in one fixed compact set. Equations BSD2--3
bound the surviving PCD pair term by C M times the mollified
Monge--Ampere integral. The standard weak convergence of Alexandrov
Monge--Ampere measures under locally uniform convergence of convex
functions applies to U*zeta_epsilon. Their masses on the retained
compact set are uniformly bounded, so the test-envelope error vanishes.
Passing to the limit proves BSD1.

The last step uses the same Alexandrov measure convention and
ordinary-density decomposition as the repository's Liu--Maly and EUT
arguments. Singularity is weaker than vanishing: a positive singular
Monge--Ampere measure is compatible with convex C1 W2,1 rank-one
potentials. Thus the lemma localizes the possible source-sensitive
chain defect to a geometric concentration measure under a bounded
slope assumption; it does not establish MTL's level preservation.
