# Audit of old-source spatial tails at bounded final velocity

Date: 2026-11-15 UTC. Auditor: `/root/independent_route`.
Status: **CHECKED; NO_GAP_FOUND in the stated GSM scope.**

Audited OST version 1,
`../notes/original_old_source_spatial_tails_survive_endpoint_velocity_weights.md`,
blob `3bd49074f5e5ad1b9a9618480194cf3369b96b99`.
The conclusion is a uniform annular probability lower bound for the
complete original process and its actual old-source mixtures. It is
not a density bound, a moment-indeterminacy theorem, or a target
counterexample.

## Finite proposal conditioning

GSM v2 `56bc611c05c4d75045a0b37a1f0ff2e354fced1a`, Section 4,
constructs the globally smooth original row by a strong small-jump
flow and finite large-proposal interlacing. The independent proposal
noise permits conditioning on the two large proposal times and their
marks while retaining a small-jump martingale. Evenness is used in
the original convention: it gives zero velocity drift, including the
compensated residual realization. Its conditional quadratic variation
is bounded by the stable upper constant times
`H integral_(|w|<=1)|w|^2 nu(dw)` for every prescribed large-jump
history. The resulting Doob bound is uniform in coefficient
derivatives and in the values of the prescribed large jumps.

The second receiving ball is selected after observing the actual
pre-second-jump velocity. Its mark probability is integrated by the
original proposal density and has the lower bound
`c R^(-d-sigma)` on the first good small-path event. The future
small-path probability is then bounded conditionally from that
actual postjump state. It is unnecessary and would be incorrect to
assert independence of that path from the first receiver. OST uses
the valid sequential integration. The no-other-large-proposal
factor concerns the independent finite proposal process and is at
least `exp(-L H)`.

The first mark ball has radius proportional to R and contributes
`c R^(-sigma)`; the return ball has fixed radius and contributes
`c R^(-d-sigma)`. The two time intervals have uniformly positive
length at ages at least `h_0`, and the two acceptance coordinates
lie below the structural lower row bound. Their product is exactly
the exponent `d+2sigma` in OST1 and OST6.

## Position and complete-law scope

Substitution of
`w_2=-v-w_1-M_(u_2-)+z`, with `|z|<=1`, into the exact integrated
velocity gives `(u_2-u_1)w_1+E`. The stated bound
`|E|<=(1+H)R_0+3HB+H` is valid (and more than sufficient).
The two time windows give a flight duration between `h/2` and
`3h/4`; the first mark has length between `15R/16` and `17R/16`.
Thus the stated annular constants follow after increasing the
structural threshold R. The final velocity bound is `1+B`.

Every selected condition specifies an event inside the full law.
No physical continuation has been replaced or killed. Conditional
application after a genuine source is valid for GSM's strong
realization, and integration of a positive compact birth
subpopulation only proves a lower bound on its complete descendant
population. NCM's per-color compact birth input therefore has the
claimed exact scope. The auditor previously recovered that native
source definition and audited NCM; this shared provenance is
disclosed.

## Tail consequences and their limits

Any fixed positive continuous endpoint velocity ground has a
strictly positive minimum on the bounded final-velocity ball. This
proves OST8. Multiplication of its lower bound by
`exp(a(c_X R)^gamma)` and letting R tend to infinity proves OST9
without an interchange of divergent integrals or a moment assumption.

For the JBP observation, on the additional independent Gaussian
unit-ball event, the displacement from X remains uniformly bounded
for `tau<=H` and `epsilon<=1`. The output ground is therefore
bounded below by `exp(-C R^beta)` on the same annular event, proving
OST10. This excludes a structural compact-parent spatial tail scale
improving like `tau^(-beta)` as tau tends to zero. It leaves intact
the possibility of a more subtle native classifier approximation:
OST10 alone neither bounds its color-dependent polynomial defect
from below nor establishes moment indeterminacy.

The stated restriction to GSM's actual smooth original realization,
or another realization having the specified proposal conditioning,
is essential and is correctly retained. No unproved uniqueness
claim for arbitrary measurable martingale problems is used.
