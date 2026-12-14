# Independent audit of LCO37: literal annealed copy on static wells

Date: 23 November 2026. Auditor: `/root/proof_frontier`.
Candidate: `../notes/potential_literal_annealed_copy_static_reserve_obstruction.md`,
exact Git blob `2024ad76ec72d87c7ffe2bfbdf59281634444359`.
Verdict: **NO_GAP_FOUND in the declared static comparison obstruction**.
It is not a native selected-history or target counterexample.

I read the complete candidate and rechecked its HCC/HPE/ACD inputs
against their exact formulas. The FDT construction was independently
derived in this research window. The present source changes the well
radius with the observation age and retains the actual capped future
covariance law, so it requires the additional estimates checked below.

## Exact experiment and full physical reserve

For the equally weighted two atoms, the Gaussian likelihood ratio
is exp(2 kappa^2 v_* R_y), and the minimizing decision is exactly
c tanh(kappa^2 v_* R_y). Integrating its actual minimum gives C4
with factor c^2. The two one-source squared errors agree by symmetry,
so either one equals the displayed total risk. The source Euler
equation also gives C6 with factor 1/c, not an approximation.

The true joint Bregman is bounded above by its receiving loss plus
C(H/L) times the old own amplitude. This follows from the exact
sender height derivative, bounded height increment, and bounded
decision increment; its wrong-cap derivative is zero. Every receiver
outside the two wells has zero loss. Inside a well, replacing its
height by h_* increases the loss. The stated pointwise comparison
between p_(v_*) and p_(v_*-2r), followed by monotonicity in the
Gaussian mean, proves C9 also for color-switching marks.

On the small-mark core the heights are exactly constant, so the
Bregman equals the squared decision increment. The derivative bound
in C11 and the shifted Gaussian calculation are valid. From C5,
the ratio of the risks with separations v_*-2r and v_*-4r is bounded
by C exp(-c kappa^2 v_* r). Multiplication by kappa^4 v_*^2 r^2
is therefore uniformly bounded. This proves C12 and the full
singular small-mark estimate. The own curvature is at most
C H r^(-sigma), and C6 gives the stated exact weighted source
bound. Thus C7 includes both the small core and all large tails.

## Laplace representation and the record sequence

The auxiliary Brownian exit-time transform has the exact factor
sqrt(2s). Substitution s=gu/2 yields C17 with
A=g(1+T_Z)/2. The auxiliary variable is used only for this scalar
identity. Since A>0, the logarithm ell is strictly increasing and
concave, tends to infinity, and has a smooth convex inverse U.
Positive-u differentiation is dominated by A^k exp(-uA).

The conditional velocity variance g^(-1) is bounded by a positive
covariance norm. Its exponential moment gives the upper risk bound
by splitting Q at sqrt(u). A fixed positive-probability event g<=G
gives the lower risk bound through C5. These arguments prove the
two broad growth bounds in C19 without a sharp covariance-tail
asymptotic.

For p=3, U(n)/n^p tends to zero, so unbounded record minima exist.
The left derivative at a record minimum gives C21. Convexity and
U(0)=0 imply U'(s)>=U(s)/s; integration over [n-1,n], followed by
the record property, gives C22. The chosen c_0<=1/64 more than
suffices for the decrement comparison in C24. Monotonicity of ell
then gives the exact factor e in C25 with the unchanged law of g.

## Physical-coordinate shear and actual copy

With the prior fixed in current physical coordinates, increasing t
shears every retained future vector as well as deleting boundary
marks. The shear generator is E=[[0,1],[0,0]], and the boundary
identity in C26 has the stated sign. For Gamma=[[A,B],[B,C]], its
infinitesimal changes are dA=2B, dB=C, dC=0. Consequently

    d(C-B^2/A)=-2B(C-B^2/A)/A>=0

because the actual future covariance has B<0. The exact two-atom
risk increases with this conditional variance. Thus the whole
literal copy is at least the scalar age derivative; it is not
incorrectly equated with that derivative. This correction is
essential. Positive-age moment bounds justify passage from finite
observer cutoffs, and the optimized value already includes every
finite-copy adaptation once.

At u=U(n_j), C21 gives the lower copy rate n_j Fbar/tau_j. The
physical floor and source are at most C r_j^(-sigma)Fbar by C7 and
C25. Their ratio to that copy is bounded by C n_j^(sigma/2-1),
which tends to zero for the entire range 0<sigma<2. Every fixed
subcritical Osgood remainder similarly has ratio O(n_j^(beta_0-1)).
The arithmetic proves the failure of C1 on the specified static class.

## Scope kept in this audit

The fields are smooth and complementary and obey the entire clipped
receiving lower barrier. Their spatially coincident atomic prior and
shrinking well radii have not been realized by the exact native
construction or by a complete source-feasible own-zero history.
The conclusion therefore rules out the proposed STATIC reserve
comparison, not an actual native-history inequality. It also does
not contradict LGR's added signed height regularizer, whose source
and gray term are absent from C1.

No correction to the frozen candidate is requested.
