# Independent audit of the initial-time entropy edge

Date: 2026-11-01. Reviewer: `/root/stable_diagnostic/audit_entropy`.

CANDIDATE_VERSION: `stable_diagnostic_initial_time_entropy.md`, STE1--6,
and the newly explicit SDE7 in `stable_diagnostic_labeled_entropy.md`.
Final inspected Git blob hashes: STE
`ee212da0c4fd41aa4604545999ffec2e56de8f4b`; corrected SDE
`72d796eb28411fe9ac2ba9445d9db3f5bfae020c`.

REVIEW_MODE_AND_ACTUAL_PROVENANCE: Separate-agent reconstruction of the
displayed covariance, entropy coupling, Mecke and edge calculations.
No formal certification or whole-target audit.

SCOPE_CHECKED_AND_NOT_CHECKED: Same complete-clock labeled additive law
as SDE1--2, now with births allowed from time zero and one fixed rational
current-velocity observation. Arbitrary initial law and accepted weights
are retained. State-dependent kernels remain outside the audited scope.

VERDICT: NO_GAP_FOUND in STE1 under the original SDE1--2 additive
Gaussian law and under corrected SDE7's bounded deterministic additive
tilts. The residual-process existence omission identified below was
repaired and the correction was inspected before this final verdict.

## Most fragile step reconstructed: split-noise entropy

For each fixed clock, let `L` include the initial state, A history and
any independent additive residual history. Its law is the same in the
two comparison measures. Given `L`, the endpoint is its mean plus an
independent Gaussian `Z~N(0,S_t)` and independent observation noise
`(0,U)`, `U~p_R`. Compare this triple with the triple whose Gaussian
mean is shifted by `(l w,0)` and whose rational noise is shifted by w.
Both output endpoints differ by exactly `(l w,w)`.

The relative entropy of product shifts is the sum

    (l^2/2) w^T(S_t^(-1))_(xx)w
                   +KL(p_R(. -w)||p_R).

This is a finite upper bound for each positive definite S_t. Common
projection to the endpoint proves STE3. The inverse block is the
spatial block of the full inverse; substituting `S_xx^(-1)` would be
incorrect, but the proof does not do that. Conditioning or averaging
over an initial law without moments does not change the comparison.

For `p_R(z)=c(R^2+|z|^2)^(-(d+3)/2)`,
`|grad log p_R(z)|=(d+3)|z|/(R^2+|z|^2)<=(d+3)/(2R)`.
Consequently every pointwise logarithmic density ratio for a shift w
is bounded in absolute value by `L_R|w|`, proving STE4. No property
of a different Cauchy potential enters this argument.

## Covariance and scale audit

Write `H_t=diag(tI_d,I_d)`. Conjugating S_t by `H_t^(-1)` replaces
each coefficient `(t-r,1)` by `(1-r/t,1)`. In the two separated
quarter-bands, the two q-weighted mean times differ by at least t/4.
The determinant/singular-value estimate thus yields one numerical
lower bound `Sbar_t>=c M_t I`. It follows that

    (S_t^(-1))_(xx)=t^(-2)(Sbar_t^(-1))_(xx)
                         <=C t^(-2) M_t^(-1) I_d.

The low-u piece in the Laplace integral for `E M_t^(-1)` costs a
constant, while its high-u piece costs `C t^(-1/alpha)`. On `0<t<=T`
the first is absorbed into a T-dependent multiple of the second.
Hence the power in STE2 is exactly `t^(-2-1/alpha)`.

The normalized exponential age mixture has denominator
`1-exp(-t/h)`. Its multiplication by `c_t=(kappa/2)(1-exp(-t/h))`
cancels that denominator, and

    c_t E_age l^2
      =(kappa/2) integral_0^t l^2 exp(-l/h)dl/h
      <=(kappa/2) (2h^2)=kappa h^2.

Convexity and the prior entropy domination therefore give STE6 with
the stated h-squared coefficient. The rational part uses only the
A first moment, bounded by its assumed second moment.

## Initial edge and weighted cap

The sum of the maximal accepted weights is pathwise telescoping:
`sum_(j<=N_A(t))2^(-j)=1-W_t`. Discounting can only decrease it.
Thus `h Z_h<=1-W_t<=G_t`; complete-clock conditioning and the common
observation preserve the measure inequality `h n<=m`. Campbell's
formula and `b<=1/2` give `E mass(n_t)<=kappa/2`.

For `0<h<=1`, the positive entropy on `[0,delta]` is therefore at
most `(kappa/2)delta log(1/h)`. On `[delta,T]`, STE6 costs at most

    C_R T+C h^2 delta^(-1-1/alpha).

At `delta=h^(alpha/(1+alpha))`, the second term is exactly O(h),
because `(alpha/(1+alpha))(1+1/alpha)=1`. This verifies the entire
STE1 bound. The compact remaining h range and the negative entropy
part are paid by the same cap and old total mass. No initial moment,
trace regularity, or simultaneous spatial smoothing limit is used.

## Qualification required for the explicit SDE7 extension

The SDE7 version inspected first assumed only normalization, evenness
and `k_(r,q)>=ell>0` for the non-A Gaussian tilt. These conditions
alone do not ensure that its infinite residual jump sum defines a
cadlag process. For example take, in dimension one and small q,

    k_q(w) gamma_q(w)
      =ell gamma_q(w)+(1-ell)[gamma_q(w-q^(-1))
                                       +gamma_q(w+q^(-1))]/2.

This is normalized, even, and bounded below by `ell gamma_q`.
However it puts a fixed positive probability at increments of
absolute size above one at every sufficiently small q. Infinite
small-q clock activity then gives infinitely many such large jumps
on a finite interval, so the proposed additive Levy construction
does not exist.

Required repair: add the intended uniform upper Gaussian tilt bound
`k_(r,q)<=L<infinity`, or explicitly assume the residual independent
additive noise is well defined with the needed Levy integrability.
The upper bound is exactly the repository's bounded-tilt situation.
Under that repair, Gaussian thinning is valid: residual marks have
uniform O(q) second moments and are centered by evenness, so their
small-q sum exists. Conditional on clock and split labels they form
an independent latent mean; the Gaussian subclock retains the lower
stable intensity. Forgetting split labels only decreases the entropy.
This verifies the intended SDE7 extension without any state-dependent
interpretation.

The qualification affects only the overbroad realization sentence in
SDE7, not the original Gaussian additive STE proof. As elsewhere,
bounded recent entropy is not itself a signed physical-current upper
bound and is not a resolution of the unrestricted Holder target.

## Correction check

The author added `ell<=k_(r,q)<=L<infinity` to SDE7, explicitly retained
evenness, and recorded the resulting O(q) residual second-moment
bound and centered L2 construction. This fixes the identified
existence issue. The corrected text was inspected directly, and the
Gaussian subclock/latent-residual proof above applies as stated.
