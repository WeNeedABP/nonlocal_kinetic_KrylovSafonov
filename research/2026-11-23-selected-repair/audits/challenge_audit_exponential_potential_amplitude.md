# Independent audit of the exponential potential-amplitude upgrade

Date: 23 November 2026. Reviewer: `/root/proof_frontier`.
Candidate: EAM37,
`../notes/potential_exponential_amplitude_and_normalized_kernel.md`,
complete frozen Git blob **6310333648762c0d8f04c90a8b4b7fed6f3e59bc**.

**Verdict: NO_GAP_FOUND in the quantitative moment upgrade, inverse-mass
integrability, and the stated physical affine-contrast product estimate.**
This is an independent written review, not formal verification. No sign or
completed entropy estimate for the normalized covariance defect is certified.

## 1. Exact sources and new part of the argument

I read the entire candidate, the entire PMI37 source
`68cb258ad218967e85a6f72472db5ad08a960540` and matching audit
`dbe6c16d725d1c3c6a7b37db41d2f99b84b513b4`, and the entire ACP37 source
`b05326efae305434232da62cc60ed8a8ceca355e` with its root audit.
USP37 at `066544f4eded3babe505acc900ebde741d4d5edb` was independently
reconstructed in my separate audit
`b8c49ba7be0d5e64522b74b7d201182e1478298c`.
The complete CFC/RTO covariance inputs were read in this window.

The substantive new assertion is the dependence of the inverse-clock
moments on their order p. Arbitrary finite power moments would not imply
the claimed exponential moments; the candidate supplies the necessary
quantitative growth calculation rather than making that false inference.

## 2. Truncated stable masses and the gamma ratio

CFC's separated retained variance intervals bound the directional inverse
block by g<=C min(S_1,S_2)^(-1). Raising to beta_s gives E4. It is this
directional comparison, not an unspecified inverse-matrix moment, that
has the displayed quantitative exponent.

For one retained mass, its Laplace exponent is the truncated stable
integral in E5. The full integral equals a positive structural multiple
of lambda^beta_s. The omitted tail above A_* is bounded by
A_*^(-beta_s)/beta_s, independently of lambda. Subtracting that bounded
tail proves E5 with a fixed multiplicative constant C_0, also for small
lambda. Positivity of the fixed observer intensity is essential to c_0>0.

The negative-moment identity is legitimate by nonnegativity. Substituting
z=c_0 lambda^beta_s gives exactly

    int_0^infinity lambda^(beta_s p-1)
             exp(-c_0 lambda^beta_s)d lambda
      =c_0^(-p)Gamma(p)/beta_s.

Division by Gamma(beta_s p) proves E6. Stirling's formula then gives
the p-th root proportional to p^(1-beta_s), with all bounded p>=1
absorbed into a fixed constant. The maximum of the two inverse retained
masses is at most their sum, so E8 follows without an independence premise.

## 3. The time integral retains the quantitative exponent

On the first half of the future interval, h_u is comparable to h=T-t;
the h_u^(-1) factor integrates to a structural constant, and E8 gives
the p^(1-beta_s) norm bound.

On the late half the second branch of the minimum yields precisely
h^(-delta_0)h_u^(-1+delta_0) times g^(beta_s-b_0/2). Its deterministic
integral is finite uniformly in h. If delta=1-b_0/sigma lies in (0,1),

    ||g^(beta_s delta)||_p=||g^beta_s||_(p delta)^delta.

For p delta>=1, E8 gives the smaller power
p^((1-beta_s)delta). For p delta<1, monotonicity/Jensen bounds that
intermediate norm by its L1 norm. Thus E11 and the bounded small-index
adjustment are correct. Minkowski uses only marginal moment bounds and
does not assume independence of the covariance along time.

This proves E1 with its uniform deterministic-time quantifier. Optimizing
Markov's inequality in an integer p proves the stretched-exponential tail
with exponent 1/(1-beta_s)>1. Young's inequality then gives the fixed-lambda
exponential estimate with growth lambda^(1/beta_s). The alternative series
check has n-th root O(lambda n^(-beta_s)), so it converges for every fixed
lambda. The candidate correctly retains fixed structural observer parameters.

## 4. Normalization and covariance additions

The uniform-source bound P_N<=B_N gives m_N>=exp(-gamma B_N).
Thus every fixed inverse mass moment is paid by the newly proved
exponential moment. The same proof applies after any current boundary
variance addition: USP's own-time construction leaves both P_N and its
future-integral bound B_N unchanged, while the added Gaussian still has
total mass one. There is no hidden requirement of independence between
the potential and the current covariance.

This is an expectation bound, not a deterministic positive lower bound
on every realized mass. It also does not assert an exponential moment
for a product of B_N with an unbounded inverse-covariance variable.
Only a fixed exponential parameter is established and used.

## 5. Literal physical products after normalization

The mass m_N is independent of the translated source/output displacement,
so the physical mark does not differentiate it. PMI therefore gives

    |Delta(w_N/m_N)|
      <=gamma m_N^(-1)L_N min(kappa_t|w|,1).

The supremum is bounded by m_N^(-1). Holder combines fixed exponential
moments of B_N with arbitrary fixed polynomial joint moments of L_N and
g_t. This proves E15, including their correlation, and keeps exactly the
directional age factor kappa_t^sigma=(T-t)^(-1)g_t^beta_s.

ACP's exact receiving product uses K' Delta Q+Q Delta K. Integrating in
the output retains the receiving Gaussian's mass one and the full Gaussian
L1 translation bound. Cauchy--Schwarz then places the actual small energy
Gamma_q(xi) in the first factor and E15 in the second. Its time integral is
log(T/epsilon), proving E16 with all physical marks. The source contribution
uses the normalized kernel's exact mass one and the actual |A_q xi| budget.

The small factor belongs specifically to the affine classical cap field xi.
It cannot be transferred to an order-one entropy loss that has not been
rewritten with such a phase-field increment. The candidate preserves this
restriction.

## 6. Exact normalized copy defect and remaining sign

Writing k_b^actual=k_b^conv+D_b and m_b^+=m+Delta m gives

    k_b^actual/m_b^+-k_b^conv/m
      =[D_b-(Delta m/m)k_b^conv]/m_b^+.

This is E17. Its integral is exactly zero, and both the receiving weight
and the mass correction are retained. The stated moment estimates make
the normalization factors integrable but do not alone prove convergence
of every untruncated covariance derivative, a favorable sign, or a
physical-action representation for this signed defect.

There is no conflict with the separate normalized-kernel mass obstruction:
EAM claims no universally nonnegative completed operator. Its useful advance
is the rigorous integrability of the normalization and preservation of a
specific small physical product error. The old-decision covariance pairing
and the remaining complete current still require their own estimate.
