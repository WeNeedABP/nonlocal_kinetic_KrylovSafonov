# Independent audit of the position-independent exact Holder closure

Date: 2026-10-28. Auditor: `/root/counter_new`.
Source audited: `position_independent_exact_holder.md`, blob
`94d5aba1342b871016686e06c4137afea11b685e`.
Verdict: **NO_GAP_FOUND**, conditional on the explicitly cited and
separately audited STF/STE/DSC/MRP/LSP reduction inputs. This is a
proper-class theorem for coefficients independent of position, not a
resolution of the unrestricted target.

The auditor read the entire XIH source, the complete authoritative target,
the relevant ROR2--5 and LSP2 statements, and previously independently
reconstructed NDF in
`coupling_nonlocal_doblin_fourier_counter_audit.md`. The new interfaces,
rather than an assertion that a relaxed limit remains Markov, are the
substance of this audit.

## 1. Preservation of the classical coefficient class

The original extra hypothesis is equality almost everywhere with a Borel
function of `(t,v,w)`. Galilean shifts and kinetic dilations preserve it.
Stable bounds and evenness can be imposed on that representative by
repairing its bad `(t,v,w)` sections, without a spatially dependent
repair. Outside the time/velocity domain needed at stage j the fixed
baseline gives a globally defined coefficient. It is unnecessary to
repair on the original equation/source exceptional set: this set is a
joint spacetime phase null set, and the law constructed at each finite
stage has an absolutely continuous phase marginal at each positive
deterministic time. Fubini therefore gives zero occupation of it.

The ROR cutoff is a cutoff of the classical function, not of the
coefficient in x. Its transport and receiver-tail errors are unchanged
by this extension. Replacing only `|w|<delta_j` by the deterministic
baseline has error bounded by the individual compact Hessian norm times
`delta_j^(2-sigma)`; delta is chosen only after that norm is known.
Consequently the original classical martingale realization remains
available, with no constraint-violating viscosity approximation.

At each finite stage all velocity acceptances depend only on time,
velocity and the proposal marks. The same recursively constructed
strong Markov velocity family is consequently used for all initial
positions and both tags. Borel, rather than continuous, acceptance is
sufficient. The TBI proof conditions on independent finite proposal
skeletons; at each proposal its phase map is a Borel partition between
the identity and one fixed velocity translation, both of which preserve
absolute continuity. Each positive noise interval has the additive
truncated-stable kinetic density. No uniform density bound is needed.

## 2. The marked channel survives before it is removed

The choice of one fixed integrable even J is compatible with every
finite stage. Below delta the residual additive density
`lambda |w|^(-d-sigma)-J(w)` remains at least half the original baseline;
above delta its remainder is a finite measurable proposal mechanism.
Adding the independent finite J driver yields precisely the original
finite-stage density. On the event of no such driver jumps the recursive
solution is precisely the residual recursive solution. This proves the
path-law likelihood in XIH4.1, also with the initial tag retained.

Joint tightness with the count may be formulated for the vector
`(X,V,N)` in Skorokhod space. The count has fixed rate q, its tail at a
finite horizon is tight, and its conditional increment probability is
at most q times the interval length. Together with the stable velocity
increment estimate this gives the same vector Aldous tightness used in
MRP. Thus one need not infer joint Skorokhod convergence merely from
separate coordinate convergence.

For test functions smooth in phase and bounded in the discrete count,
the fixed J part of the augmented generator is

    integral [F(x,v+w,n+1)-F(x,v,n)] J(w) dw.

It is bounded and continuous after the usual localization. Its passage
does not use coefficient convergence. The residual controlled part has
count increment zero and passes by the original relaxed-control
argument. Localizing the count and then removing that localization
identifies the limiting selected jump compensator as `J(w)dw dt`,
including the associated velocity jump and its count increment. The
limit count is unit-jump, has compensator q dt and has no jump at a
deterministic terminal time.

The ROR martingale identities can use bounded past tests of this
augmented filtration; hence the original profile remains a martingale
in the filtration in which channel removal is performed. At a fixed
terminal time the integer-valued count evaluation is almost surely
continuous under Skorokhod convergence. Its zero-event indicator thus
passes in the bounded likelihood against bounded continuous tagged
path tests. This proves convergence of the actual residual laws Q_j to
the designated residual Q_alpha. Equivalently, the standard finite
channel exponential change of law removes just J in the limit. The
truncated first moment of even J is zero, so the residual law retains
zero symmetric-truncation drift. The initial tagged distribution is
unchanged. These are exactly the LSP receiver and classification inputs.

## 3. Spatial Fourier regularity survives both limits

NDF applies to the finite-stage residual velocity family with fixed
lower constant lambda/2. The initial `(X,V,I)` distribution may be
arbitrary: conditioning on it leaves the common future velocity family,
and the initial spatial Fourier factor has modulus one. The NDF
complex-kernel total-variation estimate therefore bounds each tagged
spatial characteristic function by the stated integrable stretched
exponential. The estimate is uniform in all cutoffs, the original
coefficient, and alpha.

The positions in the actual-law compactness argument are continuous.
Consequently their evaluation at every fixed positive time passes in
each of the j and alpha limits. The common Fourier majorant is
integrable against every polynomial. Fourier inversion gives a smooth
nonnegative tagged spatial density in both limits; dominated convergence
also gives uniform spatial convergence of each fixed derivative on
time strips bounded away from zero. This step never requires a phase
density or a Markov property of the limiting law.

## 4. The contradiction and its quantifiers

LSP supplies spatial segregation at almost every positive time. TFS
applies to each positive initial tag of the actual conservative limiting
law, so both tagged spatial marginals have full support at every such
time. Choose a time at which segregation holds. One continuous density
is positive on an open ball; the other's full support places positive
mass in that ball, and its continuity then produces an open subball
where both densities are positive. This contradicts their almost
everywhere disjointness in every dimension.

The argument rules out the sharp failure family at each fixed structural
tuple and so closes the existing failure reduction to a structural
positive Holder exponent and estimate. It gives no numerical exponent.
The extra hypothesis `k=k(t,v,w)` is indispensable to the stated proof
and must remain explicit in all summaries. General measurable
position-dependent kernels remain outside the result.
