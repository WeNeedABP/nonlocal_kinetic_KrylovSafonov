# Independent audit of the Minty Airy current representation

Date: 2026-10-28. Auditor: /root/source_geometry.
Source: counter_minty_airy_reparametrization.md,
Git blob cff6855a772b8308ee44f92c6c9774b08426398a.
Outcome: NO_GAP_FOUND in MAR1--3 and the stated nonapplication in MAR4.
No finite lifted boundary measure or graph exclusion has been proved.

The full source was read and each matrix/current identity reconstructed.

1. A supremum of supporting planes over a larger compact interior
   region supplies a globally Lipschitz convex extension agreeing near
   K. Its bounded subgradients give the common compact preimage bound
   needed for convolution and passage to the resolvent limit.
   For a smooth approximation, DF=Id+D2U and DG=DF^{-1}; ordinary
   change of variables gives cof(DG)ds=(Id+D2U)dz. In two dimensions
   the cofactor is linear. Thus uniform convergence of the resolvents,
   weak-star convergence of their bounded derivatives, and distributional
   convergence of the positive Hessian measures prove MAR1.1. No area
   formula for the original possibly non-Lusin gradient is used.
2. The Lipschitz area formula for G sends its zero-determinant set to
   a Lebesgue-null base set. Take a Borel null hull if necessary. The
   positive trace pushforward in MAR1.1 gives zero trace-cofactor mass
   on its full inverse image. Positivity and the planar identity
   tr(cof DG)=tr DG then force DG=0 almost everywhere on that set.
   This step is valid even when G has nontrivial fibers.
3. On the positive-determinant region, inverse images of exceptional
   null base sets are null by the same area formula, exhausting the
   determinant by positive lower bounds. At ordinary base points the
   approximate inverse differential gives DG=(Id+A)^{-1}. This use
   can be justified on the usual countable bi-Lipschitz pieces of the
   regular set of a Lipschitz map; the Sobolev gradient has its
   approximate differential A at the corresponding base points.
   It does not require a global Lusin-N property for Id+grad U.
4. For rank-one A, DP=A/(1+tr A) and det DG=1/(1+tr A).
   The vector (A12,-A11) is in ker A. Restricting to A12>0 therefore
   gives exactly Ctilde=C/(1+tr A) and DG Ctilde=Ctilde. On the singular
   parameter region DP=Id, so the selected off-diagonal derivative is
   zero and Ctilde vanishes. The multiplicity at almost every ordinary
   base point is one because the convex potential is differentiable
   there. Applying the area formula proves the stated current
   pushforward with the correct determinant and without an omitted
   singular contribution.
5. The composition test psi composed with G is Lipschitz and its
   derivative is DG^T grad psi(G), so MAR3.3 follows exactly from
   the current pushforward. This only gives tests constant on the
   fibers of G. It does not yield div Ctilde as a finite measure on
   arbitrary parameter-plane tests.

MAR4 correctly preserves that final boundary-lifting gap. In particular,
the pointwise cancellation (Id+D2U)C=C does not justify testing the
original L1 divergence equation with phi(Id+grad U). The required
weighted approximation would contain precisely the unpaid Hessian
products. The bounded Hamiltonian representation is therefore an
exact geometric reduction, with its analytic boundary obligation intact.
