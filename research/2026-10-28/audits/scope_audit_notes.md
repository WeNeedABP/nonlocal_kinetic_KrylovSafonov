# Exact theorem, normalization, scope, and audit provenance

Sources read completely: launch_message.txt; VP local_kinetic_viscosity_pucci_bridge_20261026b.md; NLB near_local_weighted_holder_blowup_20261026b.md; NTC near_local_exact_target_corollary_20261026b.md; local_viscosity_pucci_bridge_independent_audit_20261026b.md; near_local_weighted_blowup_parent_audit_20261026b.md; mixed_near_local_and_exact_corollary_independent_audit_20261026b.md; near_local_chain_independent_audit_20261026b.md; near_local_recovery_primary_geometry_audit_20261027.md.

## Verdict and precise quantifiers

I find no error in the NTC transformation, domain margins, Euclidean pair conversion, essential-norm handling, or stated near-local scope. This assessment treats the local Liouville theorem as supplied by VP and the normalized estimate as supplied by NLB; their detailed reconstructions are assigned separately.

The proof yields the following, slightly stronger in its exponent dependence than the exact requested conclusion.

**Theorem.** For every integer d >= 1 and every 0 < lambda <= Lambda there exist s_bar = s_bar(d,lambda,Lambda) in (1/2,1) and beta = beta(d,lambda,Lambda) in (0,1) such that, for every fixed s in (s_bar,1), there is C = C(d,s,lambda,Lambda) < infinity with the following property. Let

    D = [0,1] x B_1 x R^d,
    Q = (0,1] x B_1 x B_1,
    Omega = (1/2,1) x B_(1/2) x B_(1/2).

Let K be measurable, nonnegative, increment even at every equation point, and satisfy

    lambda |v'-v|^(-d-2s) <= K(t,x,v,v') <= Lambda |v'-v|^(-d-2s)

for every (t,x,v) in Q and v' != v. If f is bounded on D and is a classical solution of

    (partial_t + v . grad_x) f
      = PV integral (f(t,x,v') - f(t,x,v)) K(t,x,v,v') dv' + h

in Q, with h in L^infinity(Q), then

    ||f||_(C^beta(Omega)) <= C (||f||_(L^infinity(D)) + ||h||_(L^infinity(Q))).

All norms of source and whole-velocity data can be essential norms. No continuity of K in its base variables is added. Increment evenness is not the source-receiver condition K(t,x,v,v') = K(t,x,v',v).

To choose the exponents, write sigma = 2s, c_d = |S^(d-1)|/(2d), and let alpha_0 be VP's ancient viscosity Liouville exponent for matrix bounds [c_d lambda, c_d Lambda]. Choose one alpha in (0,min(1,alpha_0)), e.g. alpha = min(1,alpha_0)/2. NLB supplies bar_sigma < 2. Increase it if necessary so bar_sigma > 1 (or >= 3/2). Set s_bar = bar_sigma/2 and beta = alpha/3. One can alternatively state the sharper fixed-order beta_s = alpha/(1+2s).

The threshold is existential, not explicit; dependence on arbitrary fixed ellipticity contrast is allowed. There is no assertion at s <= s_bar. The original unnormalized constant C is NOT proved uniform as s approaches one; the rescaling shrinks time and space by 2-sigma, and the target permits dependence on s.

## Exact transformation, with notation that avoids ambiguity

Fix a later physical point z_0=(t_0,x_0,v_0) in Omega. Put rho=1/16 and a=(2-sigma)rho^sigma. For transformed coordinates (tau,y,w), define

    Phi(tau,y,w) = (t_0 + a tau,
                   x_0 + a tau v_0 + a rho y,
                   v_0 + rho w),
    g = f composed with Phi.

Because 1 < sigma < 2, a <= rho. The image of (-3,0] x B_3 x B_3 is in Q:

    time >= t_0 - 3a > 1/2 - 3/16 = 5/16;
    |position| < 1/2 + 3a/2 + 3a rho <= 1/2 + 3/32 + 3/256 < 1;
    |velocity| < 1/2 + 3rho = 11/16 < 1.

Its complete receiving strip (-3,0] x B_3 x R^d maps into D because its time and spatial coordinates do not depend on transformed velocity. No extension of f outside the original spatial ball is used.

The transport identity is exact:

    (partial_tau + w . grad_y)g = a (partial_t + v . grad_x)f composed with Phi.

In detail partial_tau g = a partial_t f + a v_0 . grad_x f and w . grad_y g = a rho w . grad_x f. The sum uses v=v_0+rho w.

For physical increment rho zeta, define

    k_tilde(tau,y,w,zeta)
       = rho^(d+sigma) |zeta|^(d+sigma)
         K(Phi(tau,y,w), v_0+rho w+rho zeta).

The notation K(Phi(...), receiver) means K at the three physical base coordinates and the displayed receiving velocity. This coefficient has exactly lambda <= k_tilde <= Lambda and is even in zeta. Changing increments gives

    T g = a rho^(-sigma) L_(sigma,k_tilde)g + a h composed with Phi
        = (2-sigma)L_(sigma,k_tilde)g + h_tilde.

Thus ||g||_infinity <= ||f||_infinity and ||h_tilde||_infinity <= a||h||_infinity. Constant Jacobian rescaling preserves essential estimates.

## Pair conversion: exact formula and an explicit safe cutoff

For another point z_1=(t_1,x_1,v_1) in Omega with t_1 <= t_0, write Delta t=t_1-t_0, Delta x=x_1-x_0, Delta v=v_1-v_0. Its transformed point is

    z_tilde_1 = (Delta t/a,
                (Delta x-Delta t v_0)/(a rho),
                Delta v/rho).

The first point is 0. If the Euclidean distance delta=|z_1-z_0| is less than

    delta_0(s) = a rho / 4,

both transformed points lie in (-1,0] x B_1 x B_1: |Delta t|/a < rho/4 < 1; |Delta v|/rho < a/4 < 1; and

    |Delta x-Delta t v_0| <= |Delta x| + |Delta t|/2 <= 3delta/2 < a rho.

The symmetric kinetic distance is exactly

    max { (|Delta t|/a)^(1/sigma),
          |Delta v|/rho,
          (|Delta x-Delta t(v_0+v_1)/2|/(a rho))^(1/(1+sigma)) }.

For delta <= 1, bounded physical velocities give

    d_sigma(0,z_tilde_1) <= C_s delta^(1/(1+sigma)),

where one can take C_s as the maximum of a^(-1/sigma), rho^(-1), and (3/(2a rho))^(1/(1+sigma)). The normalized kinetic alpha-Hölder estimate yields exponent beta_s=alpha/(1+sigma). The weaker fixed beta=alpha/3 works since sigma<2. For delta >= delta_0, use |f(z_1)-f(z_0)| <= 2||f||_infinity and absorb delta_0^(-beta) into C. Adding the interior supremum proves the exact C^beta norm estimate.

Each chosen center is strictly before t=1. The normalized theorem may therefore use an interior cap where each individual classical derivative bound is finite. Its structural constant does not depend on any future margin. Alternatively apply uniformly for caps T<1 and take their supremum as T increases to 1. This retains the requested open target interval without assuming bounded derivatives at t=1.

## Essential representatives

The exterior function need not satisfy its essential bound at every point. Let M=||f||_(L^infinity(D)) and replace f outside the classical region by clipping to [-M,M]. Because f is continuous in Q, it already obeys |f|<=M pointwise there; clipping changes no interior values or derivatives. The changed set is joint Lebesgue null. Fubini gives equality of receiving velocity slices for almost every physical (t,x), and hence equality of collision integrals at all admissible base v for those slices. The clipped equation holds almost everywhere with the same essential source bound.

NLB handles this a.e. formulation by first bounding the tail uniformly, retaining only a small-increment extremal integral over classical interior receivers. That integral and Tf are continuous locally; the a.e. extremal inequalities therefore extend to the selected viscosity contact. One never substitutes a pointwise value of h at a prescribed exceptional point. This must appear in the manuscript: it is a repair already present in the latest frozen NLB, not an extra hypothesis.

## Dependency and audit table

Snapshot commit: 6612122f04d0fb6c9613e2093ce3c4e904ce10ac in lukasniebel/nonlocal_kinetic_KrylovSafonov. For stable links use https://github.com/lukasniebel/nonlocal_kinetic_KrylovSafonov/blob/6612122f04d0fb6c9613e2093ce3c4e904ce10ac/FILENAME.

| Source | Frozen Git blob | Exact role |
| --- | --- | --- |
| launch_message.txt | 524f80602f92cc3a7529e4dff5a6d3a849de0c50 | Authoritative original domains, kernel hypotheses, unnormalized equation, Euclidean estimate and dependencies |
| local_kinetic_viscosity_pucci_bridge_20261026b.md | 04ffb067a9eeee263f6c70ec7e6af0c090d9b868 | Adds viscosity approximation, error transfer, two-sided Pucci oscillation, and anchored-time ancient Liouville to named diffusion inputs |
| near_local_weighted_holder_blowup_20261026b.md | 2ff92ef6aa9d1194fdce93e7cd52a9d6e6b63879 | Conditional-on-LVT normalized near-local estimate, now including essential-representative clarification |
| near_local_exact_target_corollary_20261026b.md | bb2b49a6f8421da2b1f8f40affb84e95fa748009 | Restores the exact original domain, unnormalized kernel and Euclidean norm |
| local_viscosity_pucci_bridge_independent_audit_20261026b.md | b5b2c693f0253a75cc2defeb93b073b84b429ae0 | No gap found in added viscosity bridge and one-sided Liouville, conditional on named external inputs; contribution overlap disclosed |
| near_local_weighted_blowup_parent_audit_20261026b.md | 02b1b8056375f31d5b519925c317995e7b3e40d6 | No gap found in weighted theorem conditional on LVT; reviews prior NLB blob 641f2d21c126dde9c3f0aaaec72cc231fbc869b4 |
| mixed_near_local_and_exact_corollary_independent_audit_20261026b.md | 829d3add67f4c362441b3a91f2641e158790d933 | Checks exact-target transformation and mixed diffusion auxiliary theorem; mixed branch is unnecessary for the present pure chain |
| near_local_chain_independent_audit_20261026b.md | 513f18232b0e67e2e131d1d7666d28a6e4cff5c3 | Full-chain reconstruction, requests essential-norm clarification and freezes latest NLB; no gap found in precise near-local theorem |
| near_local_recovery_primary_geometry_audit_20261027.md | 12796d7b40f9db64ad3e6b4d16e36940de12963d | Fresh recovery check, reopens primary diffusion source and verifies actual starting-time geometry; no gap found in precise near-local theorem |

NTC's internal input list still names the previous NLB hash 641f2d21c126dde9c3f0aaaec72cc231fbc869b4. The full-chain audit explicitly explains that the newer 2ff92ef6aa9d1194fdce93e7cd52a9d6e6b63879 adds the essential-representative convention and leaves the argument intact. The manuscript should use the latest blob and document this small provenance correction, preferably only in an appendix so it does not interrupt the mathematics.

Audit independence must be described precisely. The local-bridge reviewer supplied the smooth spectral minimizer and authored the weighted blowup. The mixed/corollary reviewer authored the weighted blowup and separately audited VP. These are separate mathematical reviews with overlap, not blind peer reviews. The full-chain reviewer states they did not author the three sources; the recovery reviewer likewise did not author the frozen chain. All reviews remain written scrutiny, not proof-assistant verification or independent reproving of the external paper.

## What a self-contained exposition needs

1. State original theorem before any normalized equation, with essential norms and exact Omega.
2. Explain the main idea: when sigma tends to two, weighted renormalization of a hypothetical Hölder failure gives a nonconstant ancient viscosity limit; both tails vanish; local Liouville excludes it.
3. Define the kinetic group, dilation, central increment distance, normalized extremals, full matrix Pucci operators and which viscosity tests carry which inequalities.
4. State named diffusion occupation/hitting inputs precisely and cite Hao--Zhang arXiv:2609.15534v1. Its PDE theorem is for strong solutions and cannot simply be quoted for a continuous viscosity limit.
5. Give the new inf-convolution and spectral-selection argument, with the sequence of limits; give the geometric weak-Harnack recurrence or explicitly name it as an external theorem with complete hypotheses. A manuscript relying on those external inputs is self-contained in its new argument, not a first-principles reproof of the external diffusion theory. Do not imply otherwise.
6. Include the one-sided temporal adaptation; an ordinary interior Hölder estimate needing future time does not automatically yield ancient Liouville.
7. Include the complete selection/compactness and two-region tail proof; a bare assertion of boundedness after dividing by A_n does not pay the outer tail.
8. Include the exact final rescaling and pair conversion above; the (2-sigma) factor must not be silently added to the user's equation.

The mixed diffusion, fixed-order continuation, and coupling-obstruction branches are not dependencies of this theorem and can be omitted except for a brief scope statement.
