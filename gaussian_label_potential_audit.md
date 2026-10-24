# Review of the Gaussian observation positive-potential interface

Reviewer: theorem-interface worker, 2026-10-24. Verdict:
**NO_GAP_FOUND for GLP1--GLP4 in their stated auxiliary scope.**
This is a written mathematical reconstruction, not formal verification
or a verdict on the unrestricted target.

Frozen candidate: `gaussian_label_potential.md`, Git blob
`f9c03c8dd16c92e0b824d567f5297c0e6100ab10`.
The reviewer read the complete candidate, BP1--BP3 in
`bessel_potential_bridge.md` (blob
`ec1a7315d199f68aac831d57d81caf6d6eebdcc7`), and the complete Gaussian
rectangle in `gaussian_potential_entropy.md`. The latter's common-flow
KL and finite-source interfaces were reconstructed for the changed
Gaussian label. Provenance: the reviewer and author discussed the
Gaussian likelihood/cosh route before the author wrote the proof;
this is a separate-worker review with shared prior discussion, not a
fresh-context independent discovery.

## 1. Lower bound and relative entropy

With variance convention `Var(G_m)=m`, the likelihood ratio is
`G_m(y-w)/G_m(y)=exp(yw/m-w^2/(2m))`. Symmetry of the Bessel increment
therefore gives the cosh identity and the lower bound
`G_m J_beta >= exp(-beta/(2m)) G_m`. The Bessel second moment is beta.
Multiplication by a coefficient bounded below by l preserves this
measure comparison, including when the common spatial marginal is
singular.

The two lifted measures in GLP1 evaluate the coefficient at
`(x,v_0+w)`, as required for `G_m(a J_beta mu)`. Integrating the Gaussian
log-likelihood under the shifted Gaussian gives `w^2/(2m)`; the
coefficient does not depend on that Gaussian integration variable.
Their generalized KL is consequently exactly the expression stated
in the candidate. Marginalization contracts the finite-measure
functional `int phi(dQ/dP)dP`, with `phi(r)=r log r-r+1`. This proves
both absolute continuity and the KL bound without a density assumption
on the original prior. Its constants and the uniform choice
`m=kappa beta` are correct. No upper bound on `Q/P` follows or is used.

## 2. Common auxiliary flow

The GP auxiliary diffusion matrix is
`c [[h^2/4,-h/3],[-h/3,1/2]]`, whose vertical Schur complement is c/18.
For the common positive flows p and q, direct differentiation and
integration by parts give

    -d_h D(q|p)=int (p/b) grad(b)^T B_h grad(b), b=q/p.

Unequal masses cause no extra term because both masses are constant
in auxiliary time. Finite initial KL suffices: truncate the initial
Radon--Nikodym label to `[1/N,N]`, obtain the bounded-label identity,
and pass to the limit. Truncation moves the label toward 1, so its
phi-value is bounded by the original integrable phi-value; its L1
error tends to zero. At positive h, bounded Gaussian derivatives
give local convergence of densities and derivatives, and Fatou
passes the nonnegative dissipation. The terminal KL can be discarded.
This yields the factor 18/c in GLP2.2 without requiring a Pearson
moment or a bounded coefficient ratio.

## 3. Physical equation and integrability

The fixed Gaussian multiplier is `exp(-m eta^2/2)`. Its velocity
moment kernel is `-m partial_v G_m`; thus its transport commutator is
`-m partial_xv p`. Combining this with the GP commutator gives exactly
GLP3.1, including the negative `-c partial_vv` term. This checks the
mixed-flux sign and the factor m rather than 2m.

The local collision pairing is `-int q_v p_v/(1+p)`. Writing
`q_v=b p_v+p b_v` and applying Young gives GLP3.2. There is no circular
need to suppose that its two separate terms are integrable. At fixed
h, q_v is L1 and `p_v/(1+p)` is bounded. Alternatively, for the total
nondegenerate Gaussian kernel K, Cauchy--Schwarz gives

    p_v^2/p <= (K_v^2/K)*mu <= C_(h,m) M.

Since q has finite mass, this already proves finiteness of
`int b p_v^2/(1+p)`. For almost every h the coefficient error is finite
by GLP2.2, so the integrated Young inequality is valid before passing
to the auxiliary rectangle. Initial-label truncation is used to prove
the auxiliary KL inequality, not to replace the physical coefficient
in its PDE.

Adding independent vertical Gaussian variance m to the GP Gaussian
makes the conditional vertical variance at least m. Conditional
Jensen for the vertical score proves `I_v(p)<=M/m`, including arbitrary
singular priors. Hence the negative Gaussian diffusion has total cost
at most cT/m. The positive collision error contributes
`9T/(beta c) [H_(l,L)+L beta/(2m)]`, as displayed.

## 4. Rectangle and exact scope

The GP density bound `||p_h||_infinity<=C_c h^(-2) M` is unchanged by
an additional probability convolution. It pays the initial entropy
and finite signed source through the integrable factor
`C_c(1+|log h|)`. The repaired BP2 stopping convention includes velocity
overshoots and the terminal killing atom; the initial trace is
separate. The finite-source entropy BV rule therefore has the stated
scope and does not require selecting an arbitrary value at a source
atom.

The domination `B_h<=M_h`, auxiliary entropy identity, nonnegative
terminal entropy, and the preceding bounds give GLP3.4 with precisely
the remaining signed term

    m int_0^T int_epsilon^1 int p_v p_x/(1+p).

Every explicit `1/beta` and `1/m` factor is retained. The proof supplies
a uniformly positive posterior coefficient lower bound and a finite
KL coefficient-gradient budget for d=1, 1<sigma<2, but it supplies no
estimate for this mixed term. Its physical operator is not a positive
diffusion on arbitrary densities. The actual Gaussian-observation
constraint has not been replaced by an arbitrary small transport
drift. In particular this review proves neither projected occupation,
near-local full-contrast regularity, nor the target Holder estimate.
