# Independent recovery audit of the weighted stable kinetic potential

Date: 2026-10-27. Reviewer: `/root/recover_numeric`, at the request of
`/root/recover_obstruction`; separate from the original author and reviewer.
Frozen source: `stable_backward_kernel_singular_potential_20261026b.md`,
Git blob `8f5091c0cf6fe1454668449e820cfa21495e4311`.
Existing review read: `stable_backward_kernel_potential_audit_20261026b.md`.
Verdict: **NO_GAP_FOUND in the additive scalar potential lemma.**
This audit does not establish any arbitrary-coupling perturbation bound,
polarity statement, or obstruction to the Holder theorem.

The reviewer read the complete source and independently opened
[Hou--Zhang, arXiv:2410.18614v1](https://arxiv.org/html/2410.18614v1),
Theorem1.1 and the source-shear identity(1.9). At time one, dimension one,
the theorem gives the bound by `(1+|(x,v)|)^(-2-sigma)` for every needed
mixed derivative, since its extra factor is at most one. Its lower
estimate gives positivity. The general-time exponents displayed in the
HTML are not used; exact scaling of the specified stable process supplies
the required powers. No variable-source heat-kernel theorem is imported.

## Source derivatives and the integrable weight

Put `m=1+sigma`, `Q=2+sigma`. The backward kernel is

    K_t(Y,W)=t^(-Q/sigma)
      k_1(-t^(-m/sigma)(Y+tW),-t^(-1/sigma)W).

Both normalized arguments have W derivative `-t^(-1/sigma)`.
Thus each source W derivative is the SUM of the two target derivatives,
with that common scaling; a second derivative includes the mixed term.
The source Y derivative has factor `-t^(-m/sigma)`. These are exactly
the combinations covered by the time-one derivative statement.

On `rho=|Y|^(1/m)+|W|=1`, either the velocity coordinate has magnitude
at least1/2, or the spatial coordinate has magnitude at least `2^(-m)`.
In the latter case a fixed sufficiently small time makes `Y+tW` retain
at least half that magnitude. Therefore the normalized source has norm
at least `c t^(-1/sigma)` uniformly on the ENTIRE sphere. The derivative
upper bounds hence reduce to `C t^(-j/sigma)` for j velocity derivatives
and `C t^(-m/sigma)` for one spatial derivative. This argument covers
the velocity axis and does not assume exponential off-diagonal decay.

For `a=(2-p)/sigma`, the four small-time powers for P, phi, P_WW, P_Y
are respectively `a`, `a-1`, `-p/sigma`, and
`(1-p-sigma)/sigma`. They exceed-1 precisely under the stated sufficient
restrictions `0<p<min(1,sigma)`. At infinity the corresponding powers
are `-1-p/sigma`, `-2-p/sigma`, `-1-(p+2)/sigma`, and
`-1-(p+m)/sigma`, all integrable. The same bounds hold uniformly on
compact source neighborhoods avoiding the origin. They justify continuous
differentiation, including across `Y=0,W!=0`.

Changing variables by the exact stable dilation gives degrees `-p` for
P and `-p-sigma` for phi. The functions are positive and continuous on
the compact kinetic sphere; integrating over a fixed positive time
interval gives a positive minimum. These facts supply BOTH comparison
bounds and the differentiated slice estimates. No unproved angular
regularity is inserted.

## Potential identity and the complete jump action

The order in Chapman--Kolmogorov is correct:
`P_s K_t(z)=p_(s+t)(z,0)`. All terms in the potential identity are
nonnegative, so Tonelli is sufficient. Integrating the time weight
`a t^(a-1)` over `0<t<u` produces `u^a` exactly.

For the generator identity first restrict the time integral to a compact
positive interval. The backward equation and integration by parts give
the displayed two boundary terms minus the weighted source integral.
The small-time boundary vanishes by the uniform boundedness of K_t and
`a>0`; the large-time boundary has order `t^(-1-p/sigma)`.

Passage of the full compensated velocity integral is justified in three
regions. Near the source mark0, the integrated absolute Hessian bound is
uniform on a source neighborhood, giving a common quadratic majorant.
At infinity the potential decays and the stable tail has finite mass.
The only other receiving singularity is at `Y=0,w=-W`; this is a NONZERO
mark, so the additive Levy density is bounded there, while the receiving
potential is at most `C|W+w|^(-p)`. Its integrability is exactly supplied
by `p<1`. Positive truncated potentials are bounded by the full potential
on the remaining marks. Dominated convergence therefore yields
`(W partial_Y+D_sigma)P=-phi` pointwise off the origin, including the
velocity axis.

The last argument uses the absolutely continuous ADDITIVE difference
measure. An arbitrary coupling can create an atom at a capturing mark;
the present proof does not cover such an atom at `Y=0`. The corrected
barrier, axis treatment and finite-cutoff stopping arguments in the
subsequent chain require their own audits and are not certified here.
