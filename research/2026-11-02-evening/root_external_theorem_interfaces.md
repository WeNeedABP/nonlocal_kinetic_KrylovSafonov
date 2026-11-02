# Two primary-source interfaces checked in the evening continuation

Date checked: 2 November 2026. Status: source scope verified; neither result resolves the exact target. No claim about an exhaustive literature search is made.

## Local kinetic diffusion

Hao--Zhang, [Harnack estimates for nondivergence kinetic equations](https://arxiv.org/html/2609.15534v1), arXiv:2609.15534v1, 14 September 2026. I inspected the operator and hypotheses in Section 1.2, Theorem 1.1, and the actual smoothing identities in Section 2.1, Lemmas 2.3--2.5.

Their equation has a local second-order velocity diffusion with a bounded measurable uniformly elliptic matrix. Its coefficient potential has finitely many matrix entries. The source does not provide the needed estimate for an arbitrary increment-even fractional jump density. Applying its result directly to the saved target would change the operator. The Gaussian coefficient-potential mechanism may guide a new proof, but the fractional adaptation is a separate obligation already recognized by the saved investigation.

## Stable-like occupation times

Whitehead, [Occupation Times for Stable-like Processes](https://arxiv.org/pdf/1102.5049), arXiv:1102.5049v1, 24 February 2011. I inspected Assumption 2.1, the beginning of Section 4, Assumptions 4.1--4.2, and Proposition 4.4.

The occupation/resolvent arguments impose an additional uniform small-jump continuity condition; pointwise stable comparison and increment evenness alone are not their full hypotheses. Consequently they cannot be used to dismiss the saved shell-oscillation singular-occupation example merely because each fixed nonzero-mark coefficient is smooth.

This distinction can be checked directly for AVS's coefficient `k(v,w)=a+e sum cos(n_j v) psi(n_j w)`. Choose c with `psi(c)>0`, `v_j=pi/n_j` and `w_j=c/n_j`. Disjoint shells give `|k(v_j,w_j)-k(0,w_j)|=2e psi(c)`, although `v_j->0`. Even the unweighted normalized multipliers fail uniform continuity over small marks. The stronger condition used in the source is therefore unavailable. This calculation checks the theorem interface, not AVS's full singular-law construction.
