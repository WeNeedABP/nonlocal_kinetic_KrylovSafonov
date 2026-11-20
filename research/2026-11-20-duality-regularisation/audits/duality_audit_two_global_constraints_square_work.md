# Independent audit: two global constraints and native square work

Date: 20 November 2026. Reviewer: `/root/duality_bridge`.
Candidate: TGS34,
`notes/challenge_two_global_constraints_and_native_square_work.md`,
exact blob **535263eb8f4bc47371140456200d4b1c759c6dad**.
Verdict: **NO_GAP_FOUND in the stated finite-stage construction and
weighted source/square-work scope.** No remaining tail sign or bound
for a dual multiplier is certified by this verdict.

## Sources checked

The entire candidate was read. The complete original ODP source
**9edd85a43b8cd33bbb186cfeefc1c6de509875ac** and ZBU source
**13364903477669cc33c67f721b252a011b191c57** were reopened, including
the precise squared overshoot/moment condition and the global literal
slacks. GOT34 **083ad87e3b54e5e919023d5fbe7c5ce364a01a7a** and GST34
**fc831c5ac8fd45a437d35f9509c3c75beb07c7dd** were read in full at these
versions. GST's positive compact mild map remains an explicit
dependency for this audit; the candidate correctly supplies the new
finite-dimensional continuity required to invoke that same map.
NTR34 **3b46e22df72dd6ae53dce9107407bc1a080b4ef9** was previously
independently audited here at **4f6a8782d28669353f21097a41c219882922bb5f**.

## Reconstruction

1. **Both source weights use the correct live posterior.** Conditioning
   I on the actual live source gives E[1-2I|z]=1-2r and
   E[W-I|z]=W-r. Therefore T3 is precisely the extra weighted mean
   own-field drift and the weighted cross term in the original raw
   square identity. Neither coefficient uses the observer posterior.

2. **The first source orientation is correct.** The upper inequality
   A1<=d1 gives the stopped occupation-height bound with price d1/alpha.
   Literal exit heights are nonnegative and retained before replacing
   stopped occupation by live occupation. It supplies no pointwise
   deterministic-time or conditional source inequality.

3. **The overshoot input does not require the old ODP equality.**
   ODP's stated bound for (-W)+ +(W-1)+ is deterministic in the native
   barriers; its expectation uses only the upper-row maximal moment.
   ZBU supplies those global bounds up to the retained approximation
   cutoff error. Squaring the logarithmic barrier requires 4alpha plus
   logarithmic slack, and alpha<=beta/8 with beta<min(1,sigma) has that
   slack. The term M_j^2 P(sup|Z|>=R_j) is retained. This verifies T8
   for the newly selected row without transferring an old law's budget.

4. **The raw-square occupation really is stopped.** The literal global
   slack identity implies |clip W-I|<=F_I+c0 alpha also at the actual
   stopped receiver, not just on senders. Thus applying T6 to the
   globally nonnegative stopped own field and adding the squared
   overshoot proves T9. The wording "live state" preceding T7 does
   not limit the deterministic inequality: ZBU6 and the global lower
   bound on G_i verify the same inequality at the true exit state.

5. **The sign and terminal weight in T11 check exactly.** With
   Y(t)=E|W(t wedge tau,Z_(t wedge tau))-I|^2 and chi=T_*-t,
   integration by parts gives int chi dY=int Y dt-T_*Y(0).
   The semimartingale identity is dY=2 int M(W-r)(L_uW+f_rem)dt
   +int M Gamma_qW dt. Rearrangement therefore gives T11 with
   `-2 A2`, so the required lower inequality is A2>=-d2. The full
   crossing mark is present. The deterministic remainder can be
   made small times the finite-stage first moment before each first
   limit. A longer resource horizon is necessary to remove chi on
   a shorter wedge; T13 states precisely that restriction.

6. **The two-variable penalty has the advertised canonical control.**
   Differentiating its objective, including each factor 1/2 in the
   source functionals, gives the numerator c-tau1 b1-tau2 b2 over
   2 eta r0, with tau=beta[A^b-d]+. Clipping makes A^b monotone
   decreasing in the operator sense. Hence tau/beta-A^b(tau)+d
   is strongly monotone with modulus 1/beta on the nonnegative
   orthant. Its coercive convex variational problem has one multiplier
   vector, including degenerate source coefficients.

7. **The flow-dependent multiplier comparison is valid.** Testing the
   two orthant variational inequalities against the other multiplier
   gives T17 by strong monotonicity. The source measures sM=M0-M1
   and (W-r)M=WM-M1 make the density change linear before applying
   the weighted posterior estimate to the remaining row change.
   W is bounded at each fixed classical stage. Thus the required
   space-time L1 Lipschitz constant is finite. Its divergence in the
   later limits is explicitly allowed, and no causal contraction is
   claimed for this whole-time selector.

8. **The two penalties do not delete their resource prices.** Testing
   zero gives each violation at most sqrt(2 C_J/beta); comparison
   with an exactly feasible control gives the stated linear gain up
   to the finite quadratic regularization. Choosing beta_j after the
   actual finite-age objective makes these violations o_j(alpha).
   The allowances d1,d2 remain in T6/T12. No attainment of a
   possibly degenerate limiting two-scalar dual is needed.

## Scope

TGS establishes the declared occupation-height and weighted full W
square-work resources on its newly constructed common law. Applying
a later result which requires a supremum-in-time fidelity estimate,
an individual inverse-power birth ledger, or arbitrary further stops
would still require the separately stated justification. In particular
this audit does not infer such statements from T9 or T12, and it does
not infer a favourable adjoint current merely from the recovered
nonnegative square-work resource.
