# Independent audit of LAP27 logarithmic ambiguity potentials

Date: 2026-11-17 UTC. Reviewer: `/root/joint_current`.
Target: `notes/alternative_logarithmic_ambiguity_potential_and_heat_orientation.md`,
LAP27 v1, blob `e5d8edfb9d7364ade56a6626e77ef4a94338a8ad`.
Result: **NO_GAP_FOUND** at the written auxiliary scope. No complete
physical/noise rectangle or unrestricted target theorem is certified.

## 1. Weak-moment logarithmic truncation

I reconstructed LAP3--5. On `{P<1}`, the subdensity
`h=(P f/C0)1_(P<1)` satisfies `0<=h<=P<1`, mass `m<=B`, and a
uniform weak `p0` moment. Relative entropy against
`k(y)=c(1+|y|)^(-n-p0/2)` gives

    int h log(1/h) <= m log(1/m)+int h log(1/k).

Jensen applied to `log(1+|y|^p0)` under `h/m` bounds the second
term by `C m log(e+C/m)`. Output and entropy truncations justify
this argument without an assumed entropy integral. Since
`h log(1/P)<=h log(1/h)` and `m log(e/m)` is increasing on the
relevant subprobability range, the negative-log bound is exactly
the claimed `C B log(e/B)`. The positive-log part has coefficient
`C B log^+||P||_infinity`.

For an individual color, `log P_i=log P+log u_i` and
`U log(1/u_i)<=U log(1/U)`. Concavity of `x log(1/x)` under the
finite measure `P dy` gives the displayed bound by `B log(e/B)`.
Replacing a density by a positive bounded-label numerator changes
the logarithm by a bounded quantity. No fresh label or prior is
introduced.

The original-law weak moment and Gaussian upper covariance bound
are sufficient here. A latent second moment is not used. The
same-law SFF logarithmic selection therefore gives LAP7--9, with
the original birth/time weights and terminal-strip changes of
variables already stated in SFF. The selected fine bound is not
silently extended to an unnormalized interior `z B_z` budget.

## 2. Common-heat and ambiguity-entropy identities

For fixed latent labels, posterior means satisfy
`z_tau=D^2z+2(D log P)Dz`. Directly differentiating
`int P f(z) log P` and integrating each linear numerator twice
gives exactly

    -int P[f g^2+2g Df+(log P) Hess f[Dz,Dz]].

In particular the coefficient of `g Df` is two. The stated
integrability scope for this general signed identity is necessary
and has been retained.

For `b=P u(1-u)`, the local identity is
`b_tau=D^2b+2P(Du)^2`. With a constant cap
`M>=e sup b`, insertion into the first variation of
`int b log(M/b)` gives

    T_B(tau_1)-T_B(tau_0)
      =int_(tau_0)^(tau_1) [ int b|D log b|^2
           +2 int P(Du)^2(log(M/b)-1) ] d tau.

Both terms on the right are nonnegative. Positive covariance
floors and the weak-moment entropy bound permit the usual
truncated-entropy/output-cutoff limit. An additional direct check
is that the first term is already finite locally on such a floor:
`D log b=D log P_0+D log P_1-D log P`, `b<=P_i,P`, and each
Gaussian-mixture Fisher integral `int P_i|D log P_i|^2` is at most
`kappa` times its mass, by conditional Gaussian-score Jensen.
The integrated nonnegative identity then controls the possibly
unassumed logarithmically weighted source term. There is no
hidden initial finite-dissipation hypothesis.

For a covariance-following Gaussian cap,
`(log M)'=-L^T C^(-1)L=-kappa`, so the extra term is precisely
`-kappa B`. The fixed-cap and moving-cap formulas cannot be
interchanged.

## 3. Physical score and constants

Substitution of
`D log b=D log P+(1-2u)Du/U` into the full scalar Shannon and
Brier currents gives LAP15--16, including the cancellation that
leaves the ordinary mean coefficient `A`.

For Shannon, Young with the negative square
`lambda_g int P(Du)^2/U`, followed by
`|D Delta+Delta D log b|^2<=2|D Delta|^2+2 Delta_*^2|D log b|^2`,
gives LAP17 with the stated retained half square. For Brier, the
same computation and `U<=1/4` give exactly LAP18's coefficients
`1/(2lambda_g)`. Both coefficient-gradient terms remain visible.

Finally, the orientation and coarse-cap statements are correct:
LAP13 supplies a positive heat derivative, the fixed fine-sized
cap leaves `(log M_z)B_coarse`, and a moving cap restores the
critical clock. Pure latent-label differentiation of
`U Delta^2` is bounded by `C M0 M1 U`; applying the proven
logarithmic estimate gives LAP19 only at its declared face.
The nonincreasing constant-profile diagnostic correctly shows
why `int B_z dz<=C` does not imply an interior `int z B_z dz`
bound. Positive coefficient-channel ambiguities have the same
increasing heat orientation, not an automatic signed difference.

## Scope retained

This audit certifies the weak-moment fine-value theorem and exact
auxiliary identities. It does not pay all marks of a native
nonlocal current, remove moving coefficient labels, or cancel the
positive coarse boundary. Those obligations remain exactly as
stated in LAP27.
