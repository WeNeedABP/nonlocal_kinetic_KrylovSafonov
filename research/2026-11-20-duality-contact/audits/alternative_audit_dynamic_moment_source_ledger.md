# Scoped audit of DMT35: finite source, tail, and label ledger

20 November 2026. Reviewer: /root/duality_alternative.

Reviewed the complete note
notes/envelope_dynamic_moment_targets_and_synchronous_residual_current.md,
blob 36c6d0dd63d69fc908ace7b34411f11fb88d3aee.
This audit owns D1--D7 and their conditional finite quantitative
identities. Root is separately auditing the actual construction in D8
and the complete moment passage in D9. Those two assertions are NOT
validated by the result below.

Result: NO_GAP_FOUND in the stated finite source/tail/label ledger,
conditional on an actual process and the required chain rule.

## 1. Variational geometry and source legality

For fixed time, the objective is jointly convex in (mu,z,H).
Subtracting |z|_Q²/(2r)+kappa||H||²/2 leaves an infimum of affine
functions of (z,H), giving the claimed joint Moreau upper Hessian
bound. Strict convexity fixes the two means (y,b); a separating
feature family then fixes the entire optimizing probability.

The quadratic coercivity and bounded feature tails provide the
declared attainment and first-moment continuity. At finite kappa,
the support equation q+F+eta.Psi-p.a=c and F>=0 imply a genuine
finite active ball. The bound grows as kappa^(1/4); it is not a
uniform all-atom compactness theorem.

The elementary comparison
q(y)+|y-z|_Q²/(2r)>=q^r(z), together with Jensen for q, proves
K>=E_mu F and kappa||b-H||²/2<=K. It also supplies the uniform
second moment in D7/D24. The point competitor entrance cost in
D21 is the real q(z)-q^r(z), which is not zero at a general anchor.

All original source and label inequalities must hold at the genuine
atoms in the finite active ball. Choosing the classical source box
after that finite ball is part of the stated native order.

## 2. Reconstructed D17 identity

At a genuine support point,
S(a,w)=Delta_w(q+F+eta.Psi)-p.(0,w)>=0.
The synchronous candidate translates the ENTIRE probability, so its
mean and feature moment change by (0,w) and d(w). The center and
target change by those exact same quantities. Both mismatch
penalties are therefore unchanged on the candidate.

Using grad_z K=p-grad q^r and grad_H K=-eta, its compensated
joint increment is exactly

    E_mu S(a,w)
      -[Delta_w q^r-grad q^r.(0,w)]-G_syn(w).

The free-flow identity is
D_z K=E_mu(DF+eta.DPsi). Inserting the target drift
E_mu(DPsi+L_(k,<R)Psi) leaves
E_mu DF-eta.E_mu L_(k,<R)Psi.

Finally, because the original row is even,

    E_mu integral k S
       =E_mu L_(k,<R)(q+F+eta.Psi),

with no remaining linear p.w term. Subtract the residual work
D_res=E_mu integral(k-lambda_0)S and the q^r collision.
The eta L_k Psi terms cancel exactly, leaving

    G_ext K=E_mu(D+L_(k,<R))F
          +E_mu L_(k,<R)q-L_(lambda_0,<R)q^r
          -D_res-lambda_0 integral G_syn nu.

This is D17 with the stated sign. The proof uses no derivative of
the original source row and no source-receiver row interchange.
The lower residual floor k-lambda_0>=lambda/2 is preserved.

At fixed finite stage the effective obstacle is smooth near its
actual minima, so S=O(|w|²) there. Its small-mark integral is
legitimate for every sigma<2. The analogous joint increment is
quadratic by the joint Moreau bound. No absolute first-moment
integrability is asserted at sigma>=1.

## 3. Full tails, discount, and actual jump gaps

The decomposition
DF+L_<R F+T_R F<=A-B_0+c_R F
retains the original nonnegative receiving value at every |w|>R.
Only the QUADRATIC q collision is restricted to |w|<R.
Thus the price is C Lambda ||(Hess q)_vv|| R^(2-sigma),
not a divergent full-tail quadratic generator.

Since E_mu F<=K and c_R<=C Lambda R^(-sigma), D19 follows with
all its nonnegative costs. Discounting by exp(-C_R t) and using
K>=0 gives D20. A true jump exit retains its actual terminal value.
Localization and Fatou may be used for the terminal height, while
the nonnegative costs pass by monotone truncation.

Strong convexity of the candidate mismatch penalties gives BOTH
terms in D22. In particular the target jump equals the candidate
feature increment, so
Delta(b-H)=b_post-(b+d). Positive compensation therefore gives
the first D23 estimate. The analogous phase-mean identity gives
its second estimate. Neither estimate controls internal variance.

## 4. Native label component

The exact difference between the full and truncated label drift is
the original |w|>R tail. Cauchy--Schwarz under k nu gives

    |L_>R ell|<=C R^(-sigma/2)
                              sqrt(epsilon B_0+e).

Averaging in mu and time and applying Jensen gives the displayed
D28 drift bound. For the shared martingale, Jensen and k>=lambda
give
lambda_0 integral|E_mu Delta ell|²nu
 <=C E_mu Gamma_k(ell).
Doob's inequality then yields the squared supremum bound stated
after D28.

Combined with kappa||b-H||²/2<=K, these estimates prove the
conditional label retention D29. There is no kappa epsilon source
debit in this dynamic-target ledger. The target itself is not
silently assumed to stay in [0,1]; the bounded contact mean and
the penalized discrepancy provide the stated probabilistic control.

## 5. Exact limitations of this audit

The identities above do not construct a solution to the coupled
original-row feedback system. They also do not justify a frozen-step
limit with merely measurable original rows, or identify the
disintegration of a complete moment limit. D8/D9 are separate
obligations being reviewed by root.

The same estimates would be valid for an explicitly changed
compatible row satisfying all the source and label inequalities,
but that is a different stated scope. No compatibility of the label
source is inferred merely from the height source.

No density, common spatial component, uniform all-atom compactness,
or target Holder conclusion is obtained from this finite ledger.
