# Independent audit of the selected QSL microscopic current obstruction

Date: 24 November 2026 UTC.
Auditor: /root/two_slot_reserve.
Identifier: ASMH38.

## 1. Exact candidate and decision

Reviewed candidate:

- SMH38 version 2,
  notes/challenge_actual_selected_microhistory_current_obstruction.md,
  exact Git blob 6d8d1580eebc6440c1e01b2a0b7e0552b7f0ab07.

Decision: **NO_GAP_FOUND in the explicitly declared finite controlled-annulus, positive-source-slack microscopic-history scope.**

The conclusion is an obstruction to the enhanced (pk)^(sigma/2) current comparison on the literal original two-slot QSL objective and its own selected law at those stages. It is not a counterexample to the authoritative kinetic regularity target, to a theorem requiring the complete prescribed macroscopic native history, or to the distinct natural observer eta=p.

I read the complete candidate and the complete QSL, BPH, LPH, SPF, CRI and BOE inputs identified below. The already checked CPH proposal-subset estimates are used in their stated uniform bounded predictable even-row scope. This audit checks their assembly and reconstructs the source-ledger, optimizer/Fisher, and current-cancellation arguments. It does not assert a new unrestricted selector existence theorem.

## 2. Frozen inputs and the corrected selector scope

The principal exact source bytes reviewed are:

- QSL37: 6a6785bc7c7751d3f270abc2f932e53d56fc5a68.
- CPH38: b48b983d9b7e14cb3318c50d77a151cad16e30b7.
- BPH38: 08c1d0cb5c46b3df78c78badaf64a3bfd22e706d.
- LPH38: d527cc8e6e1f92bfb9af9eb7f935ad0dc4374041.
- SPF38: a7f88169e5beffc6e78288d821a009fc48f0e754.
- CRI38: 50856a815a48fc329c774a6e8980eb6772d58f9d.
- BOE38: 0c6fc0b3b34379969213976cc59f6498e775619e.

SMH version 1, exact 1aa2053a19f740775b322610bc76a7b26c03f601, described Section 4's raw optimizer too broadly. QSL proves its fixed finite controlled-annulus stage and refers only to separately legal further limits. I requested this distinction. Version 2 preserves the old source at the stated versions/ path and makes the finite-annulus scope explicit.

The correction is sufficient. At each fixed classical stage the fields have finite global second-derivative and sup-norm bounds. Replacing q0 by the fixed lower background outside a symmetric annulus changes its source generator by at most

    C_stage r_inner^(2-sigma)+C_stage r_outer^(-sigma).

The factor epsilon, if present in the normalized operator, is included in C_stage. Choose the annulus after the strictly positive source slack. Making this error less than half the slack retains a Slater witness for the literal full-tail constraint. This uses the same reference and box; it does not truncate the physical operator or replace its receiving fields.

QSL then supplies raw optimization on that annulus on the objective's own law, with the full background fixed outside. The full controlled-annulus stage suffices because all later estimates are uniform over bounded feasible even rows. No claim about an all-mark, zero-slack or singular-age limit is needed.

The positive source band is also supplied rather than assumed: the two original labels each have mass 1/2 and initial mean feature tending to one; the selected own-fidelity inequality preserves this. QSL's quantitative fixed-p,k colored-mass bound therefore applies throughout the declared band. The use of this bound in the lag construction is its own standard fidelity bootstrap, not an import of the reference law.

## 3. Source geometry, forcing, and the small native budget

BPH gives the original unpowered full-J reference inequality. Its common past-time kinetic mollification commutes with the constant auxiliary generators, and its convex positive cutoff retains the full receiving births. The power-chain argument therefore gives the literal VSL strict reference inequality used by SMH.

LPH's height multiplication is applied componentwise only after arranging that no physical mark connects the rare and remote active components throughout the interval. Its positive-source preservation is consequently legitimate. The logarithmic pair-height conclusion requires the stated lower bound on the least singular value of the native coordinate map. Under the explicitly imposed polynomial condition, K_k=O(log k). It is not silently extended to an exponentially ill-conditioned coordinate regime.

The normalized calendar forcing is bounded by C/H when tau0<=1, and the finite-stage extra slack may be chosen with integrated size o(1/H). This is compatible with the annulus choice, which occurs afterward.

With beta=sigma/2 and rho=k^(-1/(sigma+2)),

    w epsilon rho^(-sigma) = O(k^(-e_sigma)),
    epsilon rho^2 = O(k^(-e_sigma)),
    e_sigma = beta+2/(sigma+2)
            = 1+sigma^2/[2(sigma+2)] > 1.

Thus h can be chosen with 1<h<e_sigma. The additional QPW inequality remains possible by taking h sufficiently close to one, since

    1-beta+a beta-a = (1-beta)(1-a)>0.

The initial defect and selected forcing therefore give

    D_* <= C[k^(-e_sigma)+K_k/(kH)+1/H],
    k D_* -> 0.

The original labels are balanced exactly: the common mass is 1/2, and rare plus spectator mass is 1/2. No color is dropped in this calculation.

## 4. Exact selected ledgers and full physical energy

I checked the three ledger uses separately.

First, applying Dynkin to each original label's own feature under the selected common row and using A_q v_i>=-F bounds the total own-fidelity loss by D_*. Disjointness and 0<=v_i<=1 then give

    integral(v0+v1)dmu >= 1-D_*,
    integral(v0^2+v1^2)dmu >= 1-2D_*.

Second, summing the original full source constraints and using the endpoint upper bound v0+v1<=1 controls the actual original sending-source J and chain-birth integrals by C D_*. Each negative part of A_q v_i is pointwise at most F. The integral of their signed sum is at most the initial deficit. Hence their total absolute action is also at most C D_*.

Third, the full jump square identity gives

    A_q sum_i v_i^2
      = 2 sum_i v_i A_q v_i + sum_i Gamma_q(v_i)
      >= -2F + sum_i Gamma_q(v_i).

Here the use of v0+v1<=1 avoids any loss depending on k or the selected row. Endpoint square mass then bounds the integrated full Gamma energy by C D_*.

All these are on the actual selected marginal. They retain small marks, large marks, and the outside background. Gamma_q includes epsilon in normalized time. In the final pointwise comparison, E_native_normalized excludes epsilon; multiplying by epsilon gives exactly the energy just bounded. This convention is consistent in Sections 5 and 8.

## 5. Verification on continuous selected priors

The probability input is uniform over predictable bounded increment-even rows. It does not condition accepted adaptive jumps as though they were independent. The CPH proof uses an exogenous proposal process and a union over all its possible accepted subsets; this is precisely what makes it applicable to a row selected from the evolving objective.

Common packets concentrate at their initial centers. A rare packet exits its shrinking support with mass O(w epsilon rho^(-sigma)), and a common packet enters that support with probability O(epsilon rho^2)+O(epsilon^N). Both main terms are O(k^(-e_sigma))=o(1/k). The required small-noise condition holds because

    epsilon rho^(-sigma) log(1/epsilon)^sigma -> 0.

The remote scales may be chosen successively polynomially large, making their physical tail errors smaller than the declared powers. These bounds identify the full actual prior restricted to the rare support, not merely the surviving rare label:

    k nu_r(1) -> 1/2.

The rare-label own-fidelity error is at most D_*=o(1/k); contamination from other labels and escape to the far component have the already bounded smaller masses. Therefore the conditional native square mean on the full rare restriction tends to one. The LPH multiplier tends to one and its cost has already been charged.

The support/core statements for the deterministic fields, the far packet concentration, and the additional Gaussian noise give exactly the far output-mass and zero-common-feature core hypotheses needed by BOE. Polynomial spatial scales are relevant here: after raising Gaussian densities and volumes to powers proportional to p, they do not produce an uncontrolled factor.

None of these arguments requires a density for the actual prior, a finite prior moment, independence from the observer amplitude, or replacement of a p-dependent prior by a fixed atomic model.

## 6. Coupled optimization and the entire Gaussian copy

The color0 source remains one coupled minimizer with a rare component and a far component. CRI's disjoint-output lower bound and its single coupled trial source imply

    Q_total -> 1+f,
    f = D/[2(1+D)],
    D = sum_j alpha_j exp(-|z_j-z_r|_(Sigma^-1)^2/2).

Strictness of the scalar rare variational sandwich forces the actual rare source's normalized L2 and high-power norms to the same limit 1/(1+D). Applying SPF's Gaussian coefficient and posterior-noise argument to this actual component is legitimate: its Fisher part only needs the shrinking support and those norm limits, not separate isolated-slot optimality.

The common and far components cannot be discarded using a false assertion that their global native deficits vanish. BOE instead proves that their output powers approach their respective binary output regions. Their weighted output entropies tend to zero, and the conditional Gaussian entropy estimate makes their full scaled Fisher vanish.

The rare/far mixture estimate is with the same complete base output P. Its pointwise convexity inequality supplies a full-color0 upper bound by the sum of the component Fishers. The local actual-color0 Fisher lower bound from CRI matches the rare full limit. Thus the entire matrix, not merely a local subintegral, converges to the T stated in SMH.

I checked the scalar derivative directly:

    (1/2) partial_u Sigma : T = partial_u f.

Since Gamma=p Sigma, the two powers of p in the scaled Fisher are exactly those needed in the covariance derivative. The positive copy therefore integrates to f(u_a)-f(u_b)+o(1). This argument is pointwise and uniform over the family of selected priors; it does not average across different amplitude-dependent laws.

## 7. Full-current identity and the strict contradiction

QSL's exact own-law envelope identity is

    dQ/du = -Copy + epsilon P_Q
                         + sum_i integral pi_i A_q v_i dmu,
    0<=pi_i<=2(k+1).

The material term is pi_i A_q v_i, including its jump part. It is not replaced by pi_i Yv_i. The absolute-action ledger bounds its integral by C k D_*=o(1).

The limiting endpoint difference Q(u_b)-Q(u_a)=f(u_b)-f(u_a)+o(1) cancels the full copy integral. Consequently the signed integrated complete physical current tends to zero. The nonnegative receiving responses, quadratic response and every physical tail remain inside that identity. No pointwise absolute current convergence is asserted or required.

The three common displacement vectors span the plane. The limiting matrix T has positive physical contraction uniformly on the closed age/amplitude band. Hence p V_Q>=c>0 there. With kappa comparable to p^(-1/2),

    epsilon (pk)^beta kappa^(sigma-2) V_Q
        is bounded below by a positive constant,

because epsilon k^beta is structural. In contrast,

    epsilon p kappa^sigma
        = O(k^(-beta) p^(1-beta)) -> 0.

The full native debit multiplied by k tends to zero. Integrating any proposed comparison with fixed positive enhanced coefficient and the declared error terms would therefore give zero on the left in the limit and a strictly positive lower bound on the right.

The contradiction concerns the literal QSL finite-annulus own raw optimizer. Its proof does not rely on an arbitrary reference row having the same current, on the static atomic counterexamples, or on an unproved global selector limit.

## 8. Scope retained after audit

The candidate expressly leaves open:

- the prescribed macroscopic cohort birth and preceding native evolution;
- realization of these synthetic profiles by the complete original pre-cap construction from one classical solution of the target PDE;
- the exponentially fine native coordinate regime outside the polynomial condition;
- a distinct objective's own source and current law;
- unrestricted all-mark, zero-slack and singular-age selector limits;
- the natural observer eta=p, whose normalized activity does not have the small k^(-beta) factor used here.

Those are material restrictions. In particular, this audit does not convert an obstruction to the enhanced proof mechanism into a counterexample to the authoritative regularity theorem.

No further correction to SMH version 2 is requested.
