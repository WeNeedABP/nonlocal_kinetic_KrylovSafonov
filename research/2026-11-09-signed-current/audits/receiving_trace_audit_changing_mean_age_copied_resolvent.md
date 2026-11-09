# Independent audit of the changing-age copied resolvent calculus

Date: 2026-11-09 UTC. Reviewer: `/root/receiving_trace`.
Source: `../notes/changing_mean_age_copied_resolvent_and_prior_commutator.md`.
Frozen source Git blob: `2e6bf3bf6cf8aa7730627a47fee37f1771f4f072`.
Outcome: **NO_GAP_FOUND in the stated exact identities and scoped diagnostic**.

## 1. Independent reconstruction

I reconstructed the derivative in total variation with the birth
measure and observation fixed. For `P=BR_h C` and `Q=BR_h^2 C`, the
bounded binary-loss perspective gives

    h d_h Risk(P)=L_u(Q-P)=Risk(Q)-Risk(P)+J(Q|P).

Thus the scale receiver is the gamma-two prior and its refit sign is
positive. The backward source action uses the different birth prior
`BC` and has the negative birth-refit sign. Their difference is
exactly `-L_u(B(R_h-Id)^2 C)`. In particular the coefficient of the
age derivative in the displayed schedule is `1+h'`; setting it to
zero requires `h'=-1`, not merely a small mean age.

The algebra behind MRA11--14 also checks directly. Conditional on a
latent state,

    E_C[(i-u)^2]-(i-b)^2
        =E_C[(b-u)^2]+2(i-b)(b-E_C u).

The cross term vanishes on the current ordinary prior, while it stays
on both the birth and scale-receiving priors. Applying this identity
first to `nu-mu`, then to `mu-B`, yields MRA14 with BOTH displayed
negative cross terms. The native receiving and birth squares pay
their first Cauchy--Schwarz factors, but do not bound the remaining
second untagged prior increment against the copy-variance field.

The finite-mass normalizations are consistent: each complete measure
has the same mass `p`; the receiving square in RSE uses `nu`, not a
separately normalized time fiber. The stated square-root estimates
and logarithmic-scale integral follow with this same mass.

## 2. Physical faces and birth versions

The resolvents act on the time-augmented physical process with the
TRUE terminal phase frozen. This is required for their semigroup
algebra. When physical time is observed, the complete risk is the
sum of the interior risk and the terminal-atom risk. Therefore the
interior EAE source differs from MRA5 by exactly the terminal risk;
its age derivative must also retain the atom. The source states this
qualification and does not claim that the cap vanishes identically.

At a birth-time singularity, an ordinary copied posterior need not
have a value on `BC`. The source expressly treats those appearances
as linear test identities with a birth trace, not as a derivative of
a zero-density perspective. Their algebra is valid for any one fixed
bounded extension used consistently; the physical-source application
requires the actual trace asserted by that application. In the
positive kinetic-copy setting on an ordinary birth-time strip this
is the intended convention. No existence theorem for a canonical
birth trace of an arbitrary abstract channel is inferred here.

The ordinary field `b` on the latent birth prior uses EBT's OWN
occupation trace, and the scale receiver uses RSE's proved receiving
domination. Those two uses have the required priors.

## 3. Rapid-time diagnostic

I checked the two-state example without dropping the time coordinate.
At each retained physical time the input-output channel has
correlation `(1-2eta) exp(-2A_delta(t))`; its risk is exactly MRA18.
This posterior is independent of the exponential/gamma mixing weight,
so the scale receiving refit is zero. Its right birth trace equals
the noisy birth posterior, so the birth refit is zero as well.

Integrating the derivative of the physical-time risk against the
exponential survival weight gives MRA19 INCLUDING the terminal cap.
Differentiating in `h` at fixed `delta`, and then setting `h=delta`,
produces the weight `exp(-r)(1-r)`. Its integrals below and above
`r=1` are respectively `1/e` and `-1/e`. Thus the positive limit in
MRA21 is precisely

    (1-2eta)^2(a_- - a_+)/e.

The rates remain bounded, but this example has no vanishing original
fixed-horizon native risk, no genuine kinetic copy, and no HSA product
first birth. It therefore tests only the asserted generic second-order
resolvent shortcut, exactly as stated.

## 4. Scope

MRA identifies an additional, exact untagged prior action after the
new native scale and birth traces are used. It neither proves a
copied monotonicity theorem nor rules out a bound using the common
classical profile and its paid transport. The unrestricted target
remains open. No numerical experiment is a proof dependency.
