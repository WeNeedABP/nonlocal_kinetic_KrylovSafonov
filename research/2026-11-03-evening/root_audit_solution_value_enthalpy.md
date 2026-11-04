# Independent reconstruction of solution-value symmetrization

Date: 3 November 2026. Auditor: /root.
Source: counter_solution_value_enthalpy_holder.md,
Git blob e88ef4aa1e8961571c58353ce1b64e103bedf382.
Disposition: NO_GAP_FOUND for the stated proper class, conditional on the
explicit Imbert--Silvestre regularity theorem. Not formal verification.

## Algebra and measurable composition

Phi(u)=integral_0^u 1/a(r)dr is increasing and bi-Lipschitz for a Borel
activity bounded between positive constants. On each compact classical
patch the null-value chain-rule argument is valid: along a coordinate
line, every region of nonzero derivative has a locally Lipschitz inverse;
the inverse image of the exceptional null value set therefore has zero
measure there. On the remaining inverse image all derivatives vanish,
and Lipschitz composition has derivative zero. Thus Tg=Tf/a(f) almost
everywhere without differentiating a or introducing a singular source.

The secant ratio (f'-f)/(g'-g) belongs to [a_-,a_+] and is symmetric in
its two values. Equal-value pairs can be assigned any fixed value in that
interval since their actual increment is zero. Multiplication by the
given symmetric J yields a measurable symmetric B with the claimed full
stable bounds, and (g'-g)B=(f'-f)J exactly. The rewritten equation is
therefore Tg=L_B g+h/a(f). The final source and sup norm factors are
1/a_-; returning through beta=Phi^{-1} costs at most a_+, as stated.

The original full-kernel and increment notation was clarified during
review. Source--receiver symmetry of J is an EXTRA factorization premise;
it is never inferred from the original increment evenness. B itself need
not retain increment evenness, which is harmless for the symmetric-form
regularity theorem being used.

## Weak formulation and primary theorem interface

Root opened the primary PDF https://arxiv.org/pdf/1608.07571 and checked
its v3 identification, assumptions (1.3)--(1.7), the complete Theorem 1.5,
and Definition 5.7. The paper is Imbert--Silvestre, The weak Harnack
inequality for the Boltzmann equation without cut-off. This audit relies
on its stated theorem; it does not purport to reprove that theorem.

The symmetric bilinear identity is justified first at finite mark cutoff.
Near a compact test support, both g and f are Lipschitz, so the paired
test product is O(|w|^2). True far exterior values are bounded and are
separated from the compact support. These are integrable for sigma<2.
They establish the local velocity H^s and H^{-s} interfaces required in
Definition 5.7, together with local time continuity in L2. No individual
derivative norm appears in the regularity constant.

Pointwise stable lower and upper bounds on B give the coercive symmetric
quadratic form, both row and column tail bounds, and the directional
second-moment bound for orders below one. Its antisymmetric difference is
identically zero, so both required cancellation expressions vanish,
including the critical order. All external hypotheses have thus been
checked for the actual transformed kernel.

The fixed cylinder in SVH5 stays inside the original source domain since
r_*<=1/8 and r_*^sigma<=1/8 imply r_*^(1+sigma)<=1/64. Its required
enlarged kernel ball also stays inside the available source ball; the
symmetric exterior extension is consistent because any pair with an
original source is already prescribed symmetrically. Later-centered
patches cover close target pairs, and boundedness pays larger distances.

## Exact conclusion

For K(t,x,v,v+w)=a(f(t,x,v))|w|^(-d-sigma), with lambda<=a<=Lambda,
the desired estimate holds with exactly the allowed structural parameter
dependencies. For the more general a(f)J class, the activity contrast
a_+/a_- is retained explicitly unless it is already controlled by the
original structural bounds. The factorization is not automatic for an
arbitrary measurable mark-dependent row. The unrestricted problem is
therefore unchanged.

## Provenance reconciliation after the sixth milestone

The scope-only revision of the source, blob
59b08f6b8f343dee325018e5b18e986a14852572, leaves the audited analytic
argument unchanged. The inherited bounded-Hilbert factorization corollary
HHC, hilbert_factorization_holder_corollary_20261027a.md, blob
91d0e17d7e2a61655f7f81243d59059d028f830a, already proves the exact target
for EVERY scalar activity a(t,x,v)nu, not only a(f)nu. Root read that
corollary and its complete independent audit d90945d607b1d944bc9883cee3c8f211d4e1cc13.
The pure-scalar enthalpy argument is therefore an alternative proof, not
new theorem scope. General symmetric J without a uniform Hilbert factor
norm is the potentially broader factorization class in SVH. Its separate
symmetry premise and explicit activity-ratio dependence remain mandatory.
