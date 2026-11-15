# Fresh audit of full-mark ground-parameter curvature and anchor faces

Date: 2026-11-15 UTC.
Auditor: /root/lag_flux.
Status: **CHECKED / NO_GAP_FOUND** in the stated parameter-curvature and exact-domain scope.

## Exact binding and provenance

This audit binds GPC v1,
notes/spatial_ground_parameter_bellman_curvature_and_anchor_faces.md,
GitHub blob cccfb9bf65ab8da2851fd49f3b1b103db8136fc8, fetched and read in full.

I previously confirmed the fixed-control second-parameter-derivative input in discussion and authored the inherited EGLP note. Those contributions are disclosed in GPC and here. I independently reconstructed GPC's new full-tail convolution, arbitrary even parameter multiplier, sender-optimizer transfer, negative-curvature integral, exact anchor domain, adjoint and pinching calculation. No claim of an independent new derivation of EGLP is made.

The exact inherited interfaces used here are EGLP v2
77029d4a3a9b56b062ee4f79836d209a49244a86, FCL v1
c660ddcf041cbbd39a7383a1761c5e98a535857f, and GSL v1
03a0b2b480ae49193e12665f8cb1baeb61fc7044. I reopened the FCL/GSL reward and anchor conventions: the common harmonic field and native upper costs use one fixed future reward, all present anchor times precede that reward, and the anchor is a shearing parameter rather than a new reward terminal condition.

## 1. Fixed-control derivatives and complete parameter tails

The law in GPC1 is the same original g-ground controlled law for every parameter e. The canonical control functional, original physical state and reward remain fixed. Its positive path representation is exactly the EGLP ground likelihood identity after multiplication by G_v(e).

The frozen-row potential admits two parameter derivatives uniformly: pair the original-even small physical marks before differentiating and use relative Student derivatives through order four; use the full relative Student convolution for the large physical tail. No derivative of q, of the control, or of the physical mark coefficient is introduced.

For each fixed control, differentiating the positive terminal factor and bounded exponential gives |D^k A_b|<=C A_b for k=1,2. The analogous assertion holds for the complementary reward. The derivatives are dominated by the same nonnegative path integrand times a structural constant.

The full large-parameter-mark bound is stronger than a polynomial translation comparison and was checked separately. At e+w the path exponential differs from that at e by at most exp(2CH), uniformly in w. Tonelli then moves the complete stable tail integral onto g(V_terminal+e+w), whose relative convolution is bounded by C g(V_terminal+e). Thus

    integral_(|w|>1) A_b(e+w) nu(dw)<=C A_b(e)

uses the actual full tail and no unproved parameter moment.

## 2. Arbitrary even parameter multipliers and Bellman supremum

For a bounded nonnegative even multiplier a, pairing the small parameter marks and using the preceding second-derivative bound gives a uniform bound for L_(a,epsilon) A_b. Nearby A_b values are controlled by its relative first derivative; the complete tail is controlled by the convolution bound.

The exact conjugation formula

    G_v L_(a,epsilon)^(G_v) f_b
       =L_(a,epsilon) A_b - f_b L_(a,epsilon)G_v

therefore gives |L^(G_v) f_b|<=C f_b. Applying the same formula to 1-f_b, and using L^(G_v)1=0, gives the asserted minimum of f_b and 1-f_b. The multiplier may be selected separately at each sender because all these statements freeze it at that sender; no derivative or global regularity of that selection is required.

At positive parameter cutoff the receiving rate is finite. A sequence of controls approaching the upper value at the sender gives

    L^(G_v)P_i
       >=L^(G_v)f_b-lambda_epsilon(P_i-f_b).

The receiver inequality P_i(e+w)>=f_b(e+w) uses the same admissible control set at every parameter. Letting the sender error tend to zero before changing the cutoff gives GPC8. No receiver-dependent optimizer is inserted into an expectation.

The centered natural increment is even in w. Choosing its negative-set indicator as a and applying GPC8 yields exactly one-half of the negative-part integral. Monotone convergence in the parameter cutoff is legitimate because that integrand is nonnegative. Thus GPC9 is a bound on the complete negative curvature; it neither asserts integrability of the positive part nor defines a finite two-sided generator for an upper envelope with an upward corner.

For either immutable bit I, P_0+P_1>=1 implies min(P_i,1-P_i)<=P_I for both coordinates. Affine clipping multiplies the centered increment by 1-2eta. This proves GPC10 with the stated own-bit cost. Its source/future payment is the already verified EGLP/FCL conditional Bellman budget.

The local ordinary semiconvexity statement also checks: the complementary derivative bounds control the nearby minimum for each fixed control, Taylor's integral formula gives the lower centered bound, and a sender optimizer passes it to the supremum. No twice differentiability of the envelope is assumed.

## 3. Fixed offset and true anchor support

In dimension one, xi=(T-r)e has absolute Jacobian |e|. Hence pi(e)=|e|kappa(e) gives exactly pi(e)de dT=kappa(e)de dxi away from e=0. The excluded line has zero original auxiliary mass.

The transformed domain is precisely

    e!=0,  max(A-r,0)<xi/e<B-r.

For e<0 the use of the absolute Jacobian and the ratio inequality is correct; no orientation sign is lost. If r>=B the domain is empty. If r>=A the lower lag boundary is the genuine r<T boundary. Any additional shear cutoff remains present.

The common reward convention checked in FCL/GSL justifies holding P_i^e(r,x,v), its prefix weight and the unsheared harmonic field independent of the anchor T. The harmonic argument becomes (x-xi,v+e). The actual multiplier q(r,x,v,w) is independent of the parameter at this fixed original state, while q(r,x-xi,v+e,w) is not. Thus the reference-row issue is not removed by the Jacobian cancellation.

GPC expressly does not infer new coarse/fine source constants merely from the chosen auxiliary density.

## 4. Adjoint and pinching calculation

For a frozen original-even a(w), the natural parameter kernel has symmetric conductance a(w)G_v(e)G_v(e+w). Consequently G_v(e)^2 de is the reversible measure and the adjoint in GPC14 is exact.

At positive cutoff, integrability follows from the uniform finite natural rate, bounded log h and integrable m. The incoming change of variables is justified by the same finite-rate bound. All zero extensions and the indicator of the true anchor domain must remain inside the adjoint; discarding them would change the current.

The proposed lower adjoint bound GPC15 would indeed give the stated upper current bound: log h_i is nonpositive, so multiplying the lower bound reverses its direction and produces the cross-entropy and own-bit terms. GPC does not claim this lower bound.

For the example m_ell, its midpoint is a strict global maximum. The ordinary complete stable generator therefore has a finite strictly negative value after scaling to phi(u)=u^2(1-u)^2 on (0,1), and dividing by its midpoint value gives the leading -c_sigma ell^(-sigma).

The natural-ground correction is O(1), not another divergent term. At the midpoint m_ell(e+w)=m_ell(e-w), so its normalized increment is even and lies in [-1,0]. The paired relative ground error is O(|w|^2) on |w|<=1, integrable for sigma<2. The complete large natural rate is uniformly bounded by the Student convolution. This proves GPC16 with the asserted sign and remainder. The ordinary second-curvature ratio is also exactly -16/ell^2.

The example only rejects a uniform auxiliary-weight bound based on the stated nearly pinched product profile. It is not a native solution counterexample or a refutation of every possible anchor treatment.

## Conclusion

No correction was requested for GPC v1. It establishes a useful new complete negative parameter-curvature estimate for the actual upper values and an exact anchor-coordinate identity.

The reference multiplier, true anchor boundary layer, and the SLC sender logarithmic sector estimate remain unpaid. The proof does not claim otherwise. In particular the new parameter estimate cannot silently be substituted for a fixed-observation phase-derivative bound.

This audit was newly saved through the authorized GitHub connector after the local executor became unavailable. No inaccessible local write or new numerical calculation is claimed.
