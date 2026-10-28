# Independent audit of the actual endpoint reset-entropy obstruction

Date: 2026-10-28. Auditor: `/root/entropy_approximation`.
Candidate: `reset_trace_fixed_endpoint_entropy_failure.md`, Git blob
`bd72224d554aa58b38e6c0dd31671ebf53d2cc89`.
Verdict: **NO_GAP_FOUND** in KFE1--KFE4 within their stated endpoint scope.

I read the complete KFE candidate, FGR, FSD, PET1--PET4, and the finalized
KES construction. KES is my own construction, with a separate independent
review by `/root/reset_trace`; this audit does not replace that review or
claim another complete audit of the inherited lacunary shell theorem.

1. The mixture of the two KES solutions has a fair initial I independent
of the entire initial phase point, since both branches have exactly the
same product density. The one coefficient k is shared; selecting the law
by I does not change its displayed generator. The periodic disjoint
endpoint carriers provide one Borel chi with I=chi(X_T) almost surely.

2. FGR's finite likelihood needs the conservative stable law and the
predictable finite receiving density. Its proof of a true positive
martingale and preservation of the initial joint distribution is entirely
independent of the all-time label premise. That premise is used only for
preserving an already given equality. Therefore applying the likelihood
to this terminal equality is legitimate. Equivalence on the whole terminal
sigma field preserves that equality for every finite q. It does not infer
an occupation equality at other times.

3. FSD explicitly allows every deterministic terminal time and a fully
predictable history-dependent stable component. Its bounded backward test
cancels the actual transport and resets before expectation, so no hidden
first velocity moment is required. The zero-reset contribution is
C q^(-1-sigma) r^(-sigma). The one-reset contribution has the same bound;
for at least two resets the fresh flight variance and the Poisson moment
bound give C q^(-sigma), using sigma<2. Thus the exact comparison used by
KFE has the right powers and includes the terminal no-reset branch.

4. Under the FREE reference, I is independent of initial phase and all
reset randomness. Its posterior remains the fair prior after observing
Xbar_T+rG, so its risk is exactly 1/4 at every finite q and r>0. For
F(a,b)=ab/(a+b), the two partial derivatives on the positive quadrant are
b^2/(a+b)^2 and a^2/(a+b)^2, both at most one. Its continuous extension
at (0,0) therefore yields the stated L1 risk comparison. At
r=L q^(-1-1/sigma), the no-reset term is exactly L^(-sigma); choosing L
and then q large gives the claimed 1/8 actual risk floor.

5. For the single fixed base measure mu, bounded continuous functions are
dense in L2(mu). If f is such an approximation to chi, then bounded
convergence on the product with G gives f(X_T+rG)->f(X_T) in L2. Applying
posterior optimality first and then letting the approximation error vanish
proves delta_q->0 without a rate. The fixed q laws are not substituted
for this base measure during that argument.

6. Since chi is the same deterministic endpoint label for P and Q_q,
the derivative of the tagged endpoint law is exactly w_q(x), and it
remains w_q after adjoining the independent Gaussian. The base posterior
squared error e_q satisfies 0<=e_q<=1, integral e_q dmu=delta_q and
integral w_q e_q dmu>=rho. Bernoulli randomization and entropy contraction
give H_q>=rho log(1/delta_q)-log 2, including infinite entropy. Absolute
continuity excludes delta_q=0 when the positive risk floor holds.

7. On {w_q<=rho/(2delta_q)} the weighted error is at most rho/2. Since
e_q<=1, the complementary likelihood tail carries at least rho/2 mass,
while its base measure tends to zero. This proves failure of uniform
integrability along every sequence q_n->infinity, not only entropy
unboundedness. Holder with e_q^(p/(p-1))<=e_q yields exactly the displayed
Lp lower bound.

The conclusion is an ACTUAL reset-family endpoint obstruction, stronger
than a frozen-prior or rounded-endpoint diagnostic. It contains no bound
for Law(U,X_U) with an independent observed physical time U. Nothing in
this proof extends the KES terminal partition to a set of times of
positive Lebesgue measure, supplies the LSP sharp-classifier budget, or
refutes the original classical Holder target.
