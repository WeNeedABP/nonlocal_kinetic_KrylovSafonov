# Independent audit of one-dimensional same-position sharp-anchor exclusion

Date: 22 November 2026 UTC. Auditor: `/root/proof_challenge`.
Target: `../notes/contact_one_dimensional_vertical_sharp_anchor_exclusion.md`, exact **b36073fac742a8d7b7f59a227902f911345635e1**.
Verdict: **NO_GAP_FOUND in the stated native-family exclusion.** The source, RCL35 and the complete finite-envelope theorem were read. The current audit does not turn this exclusion into a uniform vertical Holder theorem.

## 1. One-jump common component

Conditioning on the small-mark history, the map (u,w) to (X,V) has absolute Jacobian |w|. For the two starts (0,0),(0,1), the rectangle 1.4T<X<1.5T, 2<V<2.1 has inverse marks respectively in (2,2.1),(1,1.1) at zero remainder. The inverse time fractions lie in (1/4,1/3) and (1/2,7/11), respectively. A fixed small uniform noise buffer preserves positive distances from all endpoint/time boundaries. The exact-one-large-jump probability density is bounded below after this change of variables. The small-mark maximal estimate gives probability at least one half for the retained event when T is sufficiently small. All constructed paths remain in the fixed open box, so this is a lower bound for the LIVE endpoint measures. There is no subtraction of a total exit error from a component whose mass is only order T. The rectangle area and hence common mass are exactly proportional to T.

## 2. Envelope orientation and propagated deficit

In the native convention A=Y+L_k and G=exp(-alpha F/2), the complete chain gives A G>=-alpha A_j/2+B. Thus (-Y)G<=L_kG+alpha A_j/2-B. Applying the envelope theorem to this reversed material direction gives an UPPER deficit Dynkin inequality under the forward native constant-lambda process. The quadratic (a alpha/2)[(x-tv)^2+v^2] is transported by Y, so it is compatible in both sign descriptions.

The scalar comparison in RCL has right side alpha A plus C q^(sigma/2)delta^(1-sigma/2). With q=a alpha and zero-birth deficit o_j(alpha), it gives the actual stopped bound C[o_j(alpha)+alpha A T+a alpha T^(2/sigma)]. True exit deficit is nonnegative and may be dropped when restricting to live endpoints. No unproved forward-in-the-wrong-time inequality is used.

## 3. Regularity needed at the fixed stage

The claimed weakening from full phase C2 to phase C1 and velocity C2 is sufficient here. Every supporting slope at a center also supports the C1 obstacle at each point of any active barycentric representation, since the nonnegative contact gaps average to zero. The obstacle derivative at that contact is unique, so the convex envelope has a unique supporting slope. Convexity gives phase C1; local uniform convergence in time gives joint continuity of this gradient. Frozen contact representations and local C1 time bounds give local time Lipschitz regularity.

Common translations only in velocity yield 0<=delta_w^2 Gamma<=C|w|^2 on each fixed compact. Thus D_v^2 Gamma, and hence D_v^2 delta, is locally bounded in distributions. This is the second-derivative control needed by the stable generator. Phase/time mollification is legal: the constant-row jump operator commutes, the affine drift commutator tends to zero using the bounded first phase derivatives, and the bounded full tail passes by domination. Contact birth and gap can be discarded before this passage for the stated deficit-only estimate. No uniform original x-Hessian has been assumed.

## 4. Contact legality and unscaled height

The individual quadratic localization puts every contact above the stopped reference box within radius C(a alpha)^(-1/2)+C. At each fixed alpha, the native classical stage can be chosen so its entire source region and uncut portion contain that compact. ZBU's explicit sub-sigma growth, its opposite-anchor barriers and uniform approximation then bound alpha F on the compact independently of small alpha and a>=1. In particular the original exponential G has a uniform positive floor at every selected contact. The estimate F<=2(1-G)/(g_* alpha) is therefore justified; feature control alone would not justify it.

The exact envelope identity pays both the original contact deficit and its Qbar displacement variance. Lifting a common endpoint SUBMEASURE through each original contact kernel only decreases the corresponding nonnegative resource integrals. After division by its mass cT, the source term alpha A T gives height CA, and the nonlinear term gives CaT^(2/sigma-1). The same calculation gives displacement variance C[A/a+T^(2/sigma-1)]. All factors of alpha, a and T in V9 are consistent.

## 5. Parameter order and conclusion

Choose H from A, then the required native separation length epsilon_* from H, then a so A/a is small, then T so both aT^(2/sigma-1) and T^(2/sigma-1) meet the declared bounds. This is possible for every sigma<2. Markov and a union bound leave positive mass with both own heights at most H and both contacts near the common center. The native exact UNIT joint modulus bounds their value difference by exp(-alpha L), whereas their original heights give the lower bound 1-2alpha(H+c_0)-o_j(1). Passing the classical stage first and then taking alpha small contradicts L>2(H+c_0).

The extension to a small spatial anchor gap follows from the strict buffers in the one-jump inverse map; the allowable gap is fixed only after T. The phase-density argument is genuinely one-dimensional: for d>1 one jump does not have enough continuous parameters for a full 2d-dimensional phase component.

The theorem assumes the complete unit joint sharp-modulus family and nonnegative zero-birth heights. VM25/VSI prove vertical-to-joint regularity only with a structural constant, not a near-one sharp normalization. The source expressly retains that gate. The present verdict concerns the conditional anchor exclusion only. No repair was requested.
