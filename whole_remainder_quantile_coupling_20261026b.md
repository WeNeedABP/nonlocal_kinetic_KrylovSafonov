# Quantile coupling of the whole even remainder

Date: 2026-10-26. Author: `/root`. Status: auxiliary candidate, self-reconstructed; separate review requested.
This supplies a control for the existing kinetic coupling investigation. It does not prove a global contracting cost or the target Holder estimate.

The complete target is in `launch_message.txt`. Inputs inspected: `coupling_probe.md` (KP6, KP14, KP15), `coupling_transport.md` (CTM1--4), `finite_annulus_assignment_coupling_20261026.md` (FAC), and `tail_transport_all_dimensions_20261025b.md` (TAD1). CTM transports the unequal residuals left by an asymmetric reset of an IDENTICAL floor. The construction here instead couples the two WHOLE remaining original even kernels after reserving a smaller common floor. The tail maps themselves are existing TAD1 machinery; the new statements are their difference bounds, sharp constant, and finite-proposal implementation for this coupling use.

Write sigma=2s in (0,2). All assertions first concern scalar instantaneous kernels at two arbitrary source states. Parameters may depend measurably on those states and on time.

## WRC1. Whole-remainder coupling and sharp difference tail

Let nu_i(dw)=k_i(w)dw be even and satisfy

    a |w|^(-1-sigma) <= k_i(w) <= A |w|^(-1-sigma),  0<a<=A.

Define F_i(x)=integral_x^infinity k_i(w)dw for x>0. Each F_i is continuous and strictly decreasing from infinity to zero. Let x_i(q)=F_i^(-1)(q), q>0. Then

    (a/(sigma q))^(1/sigma) <= x_i(q) <= (A/(sigma q))^(1/sigma).

The joint measure consists of (x_0(q),x_1(q))dq and (-x_0(q),-x_1(q))dq. Both marginals are exactly nu_i. The difference mark is +/-d(q), where d(q)=x_0(q)-x_1(q) can have either sign. Put

    D=A^(1/sigma)-a^(1/sigma).

Then |d(q)|<=D (sigma q)^(-1/sigma). In particular the nonzero difference measure N satisfies

    N(|z|>r) <= (2/sigma) D^sigma r^(-sigma).       (WRC1.1)

This bound follows by counting q for which the displayed envelope exceeds r. The joint measure is a Levy measure since its integral of 1 wedge (w_0^2+w_1^2) is bounded by the sum of the marginal Levy integrals. Simultaneous sign reversal preserves the joint measure, so the difference measure is even. With symmetric coordinate truncation, its drift is zero: apply the symmetry on annuli first. There is no unrecorded compensation drift. For a bounded C2 scalar difference test phi its generator is exactly

    R phi(W)=integral_0^infinity
       [phi(W+d(q))+phi(W-d(q))-2phi(W)]dq.         (WRC1.2)

If k_0=a |w|^(-1-sigma) and k_1=A |w|^(-1-sigma), then |d(q)|=D(sigma q)^(-1/sigma), and N(dz)=D^sigma |z|^(-1-sigma)dz. Thus the upper-tail constant in (WRC1.1) is attained. No assertion that this coupling minimizes a nonconvex kinetic angular cost is made.

Joint measurability follows from measurable parameter integration for F_i and monotone inversion; for example {x_i(q)>r}={F_i(r)>q}. No source-state, angular, or radial continuity of k_i is assumed.

## WRC2. Generator envelopes and the contrast gain

For fixed W define the increasing second-difference envelope

    omega_W(r)=sup_(|z|<=r) [phi(W+z)+phi(W-z)-2phi(W)]_+.

Direct substitution of WRC1's mark bound, followed by q=r^(-sigma)/sigma, gives

    R phi(W) <= D^sigma integral_0^infinity
                                      omega_W(r) r^(-1-sigma)dr. (WRC2.1)

The integral is finite for bounded C2 tests: omega_W(r)<=min(||phi''||infinity r^2,4||phi||infinity). Consequently, for nonnegative bounds B and M with omega_W(r)<=min(Mr^2,B),

    R phi(W) <= D^sigma [1/(2-sigma)+1/sigma]
                                      M^(sigma/2) B^(1-sigma/2). (WRC2.2)

The zero cases follow by a limit. This is an UPPER bound; negative jump contributions are retained in WRC1.2 and dropped only for this envelope.

For 1<sigma<2 and A>a>0,

    D^sigma < A-a.

Indeed, x->x^(1/sigma) is strictly subadditive at two positive arguments: A^(1/sigma)<a^(1/sigma)+(A-a)^(1/sigma). As A=a+e with e/a->0,

    D^sigma = sigma^(-sigma) a^(1-sigma) e^sigma (1+O(e/a)).

At sigma=1, D=A-a. Below order one this particular D^sigma is larger than A-a. The alternative synchronous-common-plus-independent-mismatch construction remains available at every order.

Important limitation: a tail bound is NOT a pointwise density bound. General d(q) can have plateaux, producing atoms in N. Thus D^sigma cannot simply replace A-a in an integral against the actual positive second difference. WRC2.1 uses its increasing envelope; a profile-specific comparison must pay that change. The constant-kernel case has the exact stable density and has no such envelope loss.

## WRC3. Reserve a smaller common floor for capture

For the original pair lambda nu<=K_i<=Lambda nu, reserve c nu with 0<c<lambda, where nu(dw)=|w|^(-1-sigma)dw. Use this floor for a finite-annulus FAC control, synchronizing its complement. Couple the entire remaining measures K_i-c nu by WRC1. Their bounds are a=lambda-c, A=Lambda-c, so the difference-tail coefficient is

    D_c^sigma=[(Lambda-c)^(1/sigma)-(lambda-c)^(1/sigma)]^sigma. (WRC3.1)

The reserve and remainder are disjoint intensity budgets. Unlike taking the whole lambda floor, a strict reserve leaves positive a and hence the higher-order contrast improvement. Every marginal remains the original K_i. The scalar kinetic transport term Y'=W is untouched. Neither WRC3.1 nor FAC supplies a global sign for the sum of transport and jumps.

## WRC4. Exact finite-proposal implementation and cutoff error

An instantaneous joint Levy measure alone does not justify a rough state-dependent infinite-activity SDE. Here is a finite-proposal implementation within the repository's classical cutoff method.

Choose constants b,c>0 with b+c<lambda. Use a shared additive stable baseline (b+c)nu; on a fixed annulus E bounded away from zero, replace the c portion by the chosen finite FAC coupling. For the remainder define

    k_i(w)=K_i(w)-(b+c)nu(w),
    a=lambda-b-c>0, A=Lambda-b-c.

For an individual microscopic cutoff eta smaller than the inner radius of E, put M_i=F_i(eta). Define

    x_i^eta(q)=x_i(q) if 0<q<M_i, and 0 otherwise.

Use paired marks +/-(x_0^eta(q),x_1^eta(q)) with dq for 0<q<Mmax, where Mmax=A eta^(-sigma)/sigma. Include null marks if both entries vanish. This has finite deterministic dominating rate 2 Mmax and exactly the two residual marginals k_i(w)1_(|w|>eta)dw. Add shared small jumps (lambda-b-c)nu 1_(|w|<=eta). The full coordinate kernel is exactly

    K_i^eta(w)=lambda nu(w) for |w|<=eta,
               K_i(w)       for |w|>eta.

It satisfies the ORIGINAL bounds lambda,Lambda and exact increment evenness. All infinite-activity noise in this construction is additive and shared; the state-dependent joint marks are finite-rate proposals with measurable maps. Interlacing yields an actual coupled process for every fixed eta. The FAC annulus rates may be stopped in a compact region where bounded, as in its original statement. This construction makes no limiting-process or uniqueness assertion for the raw measurable kernels.

Let R_eta be the finite rank-difference generator. On any region where the needed velocity second derivatives of phi are bounded, the difference from the full R satisfies

    |(R_eta-R)phi(W)| <= C(a,A,sigma) ||phi''||infinity eta^(2-sigma). (WRC4.1)

For completeness put m=min(M_0,M_1). For q<m, both marks are unchanged. Since m>=a eta^(-sigma)/sigma, for q>=m the full marks are at most (A/(sigma q))^(1/sigma)<=C eta. The centered second difference of either the full difference mark or the cutoff difference mark is bounded by ||phi''||infinity times the squared mark. The full squared-mark integral on q>=m is at most

    C integral_m^infinity q^(-2/sigma)dq <=C eta^(2-sigma),

because sigma<2. The cutoff contribution vanishes above max(M_i)<=Mmax; on its remaining interval it is bounded by C eta^2, whose integral is at most C eta^2 Mmax. Summing proves WRC4.1. The common baseline and added shared small jumps give zero difference generator and do not alter this estimate.

For a compact classical kinetic test fixed before eta is chosen, WRC4.1 permits the same individual-cutoff order used by the established classical interface. It does not give a uniform curvature bound on an unknown family of kinetic cost functions. It also does not estimate arbitrary exterior exit values of a new observable without separately retaining those exits.

## WRC5. Directional extension

In dimension d, use ordinary sphere measure dtheta and the scalar ray densities k_i(theta,r)=|r|^(d-1)K_i(r theta). Each is even in r. Apply WRC1 at each theta and integrate the paired scalar marks along theta with dtheta/2. The factor 1/2 corrects signed-radial double counting, as in TAD1. Each original marginal is exact. The difference tail obeys

    N(|z|>r) <= (|S^(d-1)|/sigma) D^sigma r^(-sigma).

For smooth vector tests the same proof uses the norm of the velocity Hessian and the raywise second-difference envelope. The finite cutoff proof is integrated over theta, whose measure is finite. No full-dimensional ellipticity of the DIFFERENCE process is asserted; it can be supported on lower-dimensional sets. Thus this is a usable all-dimensional coupling control, not a projected-occupation or Holder theorem.

## Next executable use

For sigma>1, compare the full rank integral WRC1.2 (not merely the tail envelope) with the independent mismatch in a fixed candidate angular profile, reserving b+c<lambda for an actual finite implementation. For arbitrary original kernels, use WRC2.1 or a sharper justified profile bound. A global all-angle negative generator, stopping/exits, and the original PDE oscillation bridge remain open. The existing sigma=1 assignment search receives no contrast-coefficient improvement from this particular construction.
