# Reconstruction of the midpoint logarithmic passive budget

Date: 2026-10-27. Reviewer: `/root/viscosity_approximation`.
Candidate: `logarithmic_midpoint_passive_budget_20261027a.md`,
frozen Git blob `bf661d288e811c85153a44156e1b1fcf218f4ac0`.
Verdict: **NO_GAP_FOUND in LGM1--LGM7** in the stated frozen-prior scope.
This is independent written mathematical scrutiny, not formal verification.

The candidate was read completely, and HCB2--HCB5 were reread for the
joint likelihood, centered-current, and uniform-in-exponent bounds.
The reviewer previously reconstructed HCB and the matrix energy
comparisons in FPC. The midpoint proposal was discussed with the author
before this audit; the derivation below was independently checked.

## LMA1. The midpoint debit is the correct conditional variance

With independent `G,W~N(0,Sigma/2)`, put `U=Z+G` and `Y_+=U+W`,
`Y_-=U-W`. The two Markov chains `Z -> U -> Y_+` and
`Z -> U -> Y_-` give, by the projection theorem in L2, the exact two
losses `Risk(Sigma)-Risk(Sigma/2)`. Conditional on Z, the two endpoint
noises are independent because their Gaussian cross covariance is zero.
Consequently their squared difference is twice the conditional variance
of the Sigma-posterior readout. The triangle bound through the midpoint
readout gives the factor two in LGM2.1.

This does not assume a density for the prior, positive atom masses,
or independence of a state-dependent current from its hidden state.
The joint Gaussian likelihood comparison is applied only afterward,
while retaining the actual conditional law of the current mark.

## LMA2. The two full-current-size bounds

For `g(Z)=E[m_Sigma(Z+G_Sigma)|Z]`, the bounded variable
`|m_Sigma(O)-g(Z)|^2` has original expectation at most `2ell`.
HCB's joint Renyi estimate has conjugate exponent at most
`C(1+q/A)`. It therefore gives the shifted readout estimate with
power `c/(1+q/A)`. Inserting g between the two readouts proves the
claimed bound for their squared difference D. The ell=0 case follows
at every finite q by absolute continuity of the same joint Gaussian
shift and yields zero current.

For the absolute current, the exact quadratic identity gives
`|T|<=2sqrt(D)+D<=3sqrt(D)`. Combining this with the original centered
Gaussian bound `C min(1,q/A)` is legitimate under the same actual mark
law. With `k=q/A`, the integral on `k<=1` of
`k^(-1-a)min(k,exp(-cs/2))` is exponentially small in s. On `k>=1`,
the substitution `u=s/k` gives the decay `(1+s)^(-a)`.
Thus the absolute full-q logarithmic bound follows without discarding
a negative current contribution.

For the positive part, the same exact identity gives
`T_+<=2sqrt(Risk(Sigma)D)`. On `k<=1`, integration of the minimum of
k and `sqrt(Risk)exp(-cs/2)` supplies the factor
`Risk^((1-a)/2)`. On `k>=1`, the bound has factor `sqrt(Risk)`,
which is no larger than the former factor since the risk is at most
one and `(1-a)/2<1/2`. This verifies LGM3.5, including its specified
theta and its zero-risk convention.

Finally `Phi_a(ell)=log(e/ell)^(-a)` is increasing and concave on
`[0,1/4]`: its second derivative has sign
`a+1-log(e/ell)<0`. The continuous value at zero is compatible with
Jensen's inequality.

## LMA3. Matrix telescope and copied moments

For the frozen unit copied covariance C, the chosen factor H_* makes
`Sigma_(h/H_*)<=Sigma_h/4` and `Sigma_(H_*h)>=4Sigma_h`.
Positive matrix order corresponds to adding independent Gaussian
noise, so posterior explained variance decreases in that order for
every prior. The insertion debit is therefore bounded by the
difference of the two separated-scale explained variances.

Integration in dh/h telescopes by translations of log h. It does
not require monotonicity of the intermediate covariance path in h.
The two endpoint values are Var(F) and zero for the compact prior
and continuous single-valued color. Their stated weaker bounded-range
version would also suffice for the inequality. This establishes the
fixed-prior insertion budget.

The Schur complement scales as `A_h=h^(1/a)A_1`. Weighting by
`A_1^(-a)` and integrating the copied covariance is valid: its inverse
moments are finite, and the additional scale factor uses only logarithms
of the upper eigenvalue and inverse lower eigenvalue. No positive
critical stable moment is introduced. Only marginal copied scaling at
each h is needed; Tonelli allows one to use a common frozen unit C
for the nonnegative scale integral.

## LMA4. Both horizon integrations retain the fine-scale tail

For the absolute estimate, the weighted measure on the finite logarithmic
window has mass proportional to its length S and total insertion debit
bounded structurally. Concavity consequently bounds the window current
by `C S/log(e+S)^a`. The chosen S cancels the factor
`H_0^(2(1-a))` in HCB's fine-horizon power bound exactly. Its remaining
tail has size at most `C/[eta(e+L_eta)^(a+1)]`. The logarithm of S
dominates a structural multiple of `L_eta`, while S has the stated
`(log H_0+ell_eta)/eta` upper bound. The coarse horizon tail is HCB's
already proved absolute integrable tail. These checks give LGM1.1.

For the positive estimate, the risk-weighted measure has mass at most
`C(1+log H_0)/eta`. The required mixed positive clock moment remains
strictly below the stable index: `2eta theta<a` uniformly over the
stated eta range. Its insertion integral is still bounded because
`Risk^theta<=1`. Jensen now applies on the entire fine-horizon interval
under this FINITE measure. The increasing function
`M/log(e+M)^a` and the mass upper bound give LGM1.2 without an iterated
logarithm.

The retained original Holder tail is essential. The logarithmic
insertion estimate alone need not have a finite full fine-horizon
integral, even if the insertion debits are integrable in dh/h.

## LMA5. Exact accepted improvement and limitation

For bounded normalized Holder seminorm, the full absolute budget is
`O(loglog(1/eta)/(eta log(1/eta)^a))`, and its positive part is
`O(1/(eta log(1/eta)^a))`. Both are strictly smaller than inverse eta,
but neither asserts a strict power improvement. They retain arbitrary
compact, possibly singular priors and actual state-dependent current
marks under their joint Gaussian law.

The power in the local insertion comparison deteriorates with q/A;
thus PIP's obstruction to a uniform positive power is not contradicted.
The rare hierarchy lower bounds are also consistent with these rates.
No actual physical-time prior derivative, source-weighted small-variance
factor, or same-clock occupation overlap has been proved here. The
unrestricted target remains outside the accepted scope.
