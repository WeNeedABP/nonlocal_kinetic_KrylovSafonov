# Audit of the shifted covariant core overlap bridge

Date: 2026-11-09 UTC. Auditor: `/root`.

Verdict: **NO_GAP_FOUND in the stated proper-class conclusion**, with the
explicit tube-radius choice recorded below. The unrestricted target is
not covered. This is a written reconstruction, not formal verification.

## Frozen sources and scope

The complete candidate SGC,
`../notes/common_core_shifted_covariance_inherited_fourier.md`, has Git
blob `8094cdf5dc296ef10f863a28c61ffe44dfe01003`.
The complete CCA, GRC, NDF and LTF sources were read at their candidate
versions, respectively `63e2d4351ff4dfb4124679ea362681a162dcccb6`,
`ff03b2f9a8f99a6c53317aaf292426fa8a9aaa25`,
`0f184cb691962419934f90accfa723bed27e1a36`, and
`967f32cd70df5c97f3097277d9c38ce60f505ead`.
The inherited XIH and distinct PGF scopes were checked. SGC is a new
bridge from the existing autonomous Fourier theorem to CCA's actual
positive-profile law; it is not a new general Fourier theorem.

The additional original-row assumption is
`k(t,x,v,w)=bar k(t,x-(t+c)v,w)` with one common real constant `c`.
All estimates are structural within this class, uniformly in `c`.

## 1. The common source selector stays in the class

Fubini in `(t,y,v)` supplies simultaneous feasibility for both profiles
for almost every `(t,y)` and almost every admissible velocity. The
finite receiving expressions are continuous for the fixed classical
pair, so feasibility extends to all interior admissible velocities.
At an exceptional base point, a weak-star limit of good even rows
preserves the stable interval and all inequalities on a countable
dense velocity set; continuity supplies the rest.

The physical-collar argument is essential. Comparing a source point
with a nearby frozen centre changes physical position by
`(y_j-y)+(t_j-t)v`; the constant `c` cancels. Thus the smooth convex
partition can be selected in `(t,y)` while preserving the original
source inequality on the required physical compact. Its modulus and
cover size need not be uniform, since neither enters the later bounds.

Replacing the sufficiently small inner marks by the lower additive
row introduces at most a fixed classical Hessian norm times
`delta^(2-sigma)`. The cutoff is chosen after that finite norm and
before applying the uniform estimates. This is a controlled source
slack, not an assumption of a uniform classical Hessian. The resulting
row has a literal consistent finite-interlacing realization and keeps
the actual core cutoff and the original full-tail inequality.

## 2. Autonomous coordinate and local-mark Fourier theorem

With `a(t)=t+c`, the pathwise identities are

    dY=-a(t)dV,       Y=X-a(t)V,

and, on a block where `a` has fixed sign,

    X_t=(a(t)/a(s))X_s-a(t) int_s^t Y_u/a(u)^2 du.

The selected row depends only on `(t,Y,w)`, so the finite-interlacing
construction indeed gives a common autonomous continuation for `Y`.
This would fail for a general hidden physical-state dependence.

One of the two specified late intervals stays at distance at least
`1/4` from the unique possible zero of `a`. On every terminal block
of length `1/16`, the normalized ratios lie in `[3/4,5/4]`. Changing
variables in the jump measure gives the factor
`|a(u)/a(t)|^sigma` and the core radius in SGC7. The deterministic
matrix in SGC8 has singular values in `[16/25,16/9]`; differentiating
it gives a norm below `20`. All these constants are independent of
`c`, including when its absolute value diverges.

I reconstructed the relevant parts of NDF/LTF. The maximal estimate
needs only the stable upper bound. The common receiver measure uses
finite marks of controlled size and the original-law first-receiver
compensation. The forced loops and subsequent common continuation
give complex-kernel contraction. LTF controls the deterministic
matrix variation on each rescaled block; a common large initial
velocity contributes only a unit phase. For sufficiently high
frequency all forced marks fit inside the fixed available core.
Low frequencies are bounded by one. Thus removing outer jumps does
not remove any channel needed for this high-frequency argument.
Fourier inversion gives the stated uniform spatial derivative
bounds, after arbitrary initial mixtures. No replacement law with
extra outer jumps is used.

## 3. Quantitative common mass and true exits

The tube path in SGC10 has bounded speed and the prescribed integral,
uniformly for the stated initial and target compacts. For the local
core version of its tube argument, choose the working tube radius
strictly below **both** `r/2` and a sufficiently small fixed multiple
of `rho` (for instance use `min(r/4,rho/16)`). Then subdivide until
each successive target displacement is smaller than that tube radius.
All reset marks lie below `rho`. This makes explicit the permitted
choice implicit in SGC5; subdivision alone would not fix an already
chosen tube radius larger than the available mark core.

The resulting positive ball-hitting probability plus the uniform
`C^1` density bound gives a common mass quantitatively. The first
tag has a point of height at least its ball average, hence a smaller
ball with a fixed height floor. The second tag hits a still smaller
ball with fixed mass; its derivative bound produces another ball
where both density floors hold. The containment and constants in
SGC11 are valid. Measurable density versions allow integration over
the selected deterministic interval.

The core velocity martingale has bounded quadratic variation. Doob's
inequality gives SGC12, so a velocity cylinder can be chosen after
the uniform un-killed overlap constant. Position remains bounded by
the time integral of that velocity. This domain choice is independent
of the native index and precedes its limit. Removing truly exited
paths deletes only the stated masses from the two occupation
measures, so their meet remains positive. CCA then uses one common
receiving velocity set, its annular budget, and the true post-exit
value on this SAME law. The resulting `eta_*/alpha` contradiction
is valid within SGC's additional covariance class.

## 4. Unpaid general obligation

The proof does not obtain a common continuation when equal values of
the transformed velocity coordinate conceal different physical
positions with different future rows. Neither source feasibility nor
selected-path budgets remove that hidden state. The target under an
arbitrary measurable original row remains unresolved.
