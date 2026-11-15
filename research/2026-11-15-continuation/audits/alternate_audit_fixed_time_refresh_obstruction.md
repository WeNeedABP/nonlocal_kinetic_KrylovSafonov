# Independent audit: the fixed-time refresh minorization obstruction

Date: 2026-11-15 UTC. Auditor: /root/independent_route.
Abbreviation: **TFA**, version 1.
Verdict: **CHECKED scoped structural counterexample**. TFO legally extends
the inherited RVP process to its focal terminal time and disproves the
stated deterministic-time positive spatial-component inference. It does
not refute a time-integrated communication estimate or the classical target.

## Exact source boundary

Read in full:

- TFO, `../notes/spatial_fixed_time_refresh_minorization_obstruction.md`,
  blob `14cd56f1a264f61e08b354a93ad42d35bcc89273`.
- RVP, `../../2026-11-14-continuation/notes/real_line_singular_carrier_persists_from_full_product_sources.md`,
  blob `84fecb4a1221fbe7e15d40527bbe12e2fd4581a1`.
- RLO, `../../2026-11-03-evening/comm_real_line_nonkinetic_occupation_obstruction.md`,
  blob `26b7c0f7d7e7a2b22dad4939a4993b34905bcac7`.

The older existence of the RLO singular real law is an inherited input.
The new terminal extension and source-time sampling are reconstructed
here. No claim of independent reproof of the older lacunary invariant-law
construction is made.

## 1. Integrability at the singular-looking terminal clock

For fixed s and t<T, the initial velocity enlargement and periodic shift
are those already proved in RVP. The transformed mark w=j/h(u) has
predictable density

    khat(Y_(q_s(u)-),h(u)w)|w|^(-1-sigma)dw du.

The deterministic clock and mark Jacobians cancel exactly. Thus the
integrated intensity of |w|>1 over [s,T) is finite, uniformly bounded
by the displayed stable upper integral. A counting measure with finite
expected count has finitely many such jumps almost surely; their
individual sizes are finite. Their sum therefore has a finite terminal
limit without requiring a first absolute moment.

The compensated |w|<=1 piece has uniformly bounded L^2 norm from its
integrated bracket. Martingale convergence gives its almost sure and
L^2 terminal limit. These two pieces construct the desired integral
on the increasing union of all buffered intervals and give finite V_(T-).
No extra continuous martingale appears in this construction.

The moving truncation is legitimate. At each fixed u<T the difference
between the real and physical cutoffs is a finite symmetric annulus,
whose signed first moment is zero by evenness. For an additional
integrability check near h=0, the absolute drift-comparison bound is

    h^(sigma-1) integral_h^1 r^(-sigma)dr.

It is O(1) for sigma>1, O(log(1/h)) for sigma=1, and
O(h^(sigma-1)) for sigma<1. All are integrable in physical time near
T. Thus the pointwise zero annular drift is not hiding an undefined
infinite drift integral.

Defining V_T=V_(T-) makes the physical velocity cadlag and bounded on
the realized compact interval. Consequently integral_s^T V_t dt exists,
X extends continuously, and h(t)V_t->0. Taking the left limit in the
exact RVP identity yields TFO7 with Y_(q_s(T)-), exactly as stated.

## 2. Terminal martingale identities and original jumps

For bounded compactly supported smooth kinetic tests, both the test
and its complete generator are bounded uniformly up to T: the
transport derivative is supported at bounded velocities, while the
velocity integral is bounded by the centered second-difference
estimate. The buffered martingales are therefore uniformly integrable
on the finite physical horizon and pass to the terminal value. A
single-time assignment of the row has no dt effect.

An independent constant-row stable continuation after T has the
required characteristics for the extended row and does not change
X_T or V_T. Thus the focal endpoint can be placed strictly inside a
larger observation interval if desired; it is not a boundary condition
at infinity.

For the actual absolutely continuous birth mixture, q_S(T) avoids the
countable jumps of each realized Y path almost surely. Thus Y_(q_S(T)-)
equals Y_(q_S(T)) almost surely as well. In particular the use of a
left limit does not delete a positive-probability real terminal jump.
This also follows from the original dt jump characteristics at fixed
internal times. All original jumps before that terminal time remain
in the construction.

## 3. The exact source-time null-set transfer

The map s->(T-s)^(sigma+1)/(sigma+1) is a C1 bijection onto its image,
with derivative bounded away from zero and infinity on [a,b], b<T.
The pushforward of beta(s)ds is consequently absolutely continuous
in internal time. The inherited pathwise ordinary-time carrier and
the preceding countable-jump observation imply

    Y_(q_S(T)-) in B almost surely.

The actual integer K_s may depend on U and V_*; periodicity of B is
enough to retain membership after adding P K_s. It is not necessary
to assume independence of K_s from that terminal coordinate.
Thus X_T belongs to the same fixed Lebesgue-null B with full birth
mixture mass. Every positive dominated terminal measure inherits
this support and has no nonzero absolutely continuous spatial part.

The absolutely continuous source-time mixture is doing real work.
The proof does not infer a pointwise terminal marginal from an
ordinary-time assertion at an arbitrarily chosen internal time.

## 4. Finite refresh channel and the scope of the failure

The displayed b_R(v,w) is even in w although rho_R itself need not be.
Its total rate is 2c_R on |v|<=R, and its support lies in |w|<=2R.
The chosen bound 2c_R||rho_R||_infinity<=lambda_0(2R)^(-1-sigma)
therefore makes it a genuine pointwise subkernel of the original
stable jump density. The second receiving branch is correctly the
reflection about the sender. Both are retained, and their removal
leaves a nonnegative even residual.

Marking that finite subkernel by auxiliary uniforms changes no
original trajectory. Every selected event defines a positive
submeasure of the existing terminal population. If its mass is
positive, its spatial law is still supported on B. No independence
of the residual noise or positivity of every proposed selection event
is needed for this argument.

This establishes failure of the proposed deterministic-time positive
Lebesgue-component/minorization inference under the structural row
hypotheses, even after full product births and finite refresh selection.
It does not supply the synchronized native classical field, opposite
anchors, a time-integrated spatial bit, or any fixed-tuple defeat of
all Holder exponents. The word "native" in the title can only be read
as referring to the unchanged original row/law in this scoped test;
the note explicitly disclaims a native sharp-failure realization.

## 5. Provenance-only update to TFO version 1.1

The revised TFO version 1.1, blob
`2c661d07d3a1d3753fcc3ae0facc5486e2877924`, adds the explicit historical
binding to FTS (`cfc07cc3f7c3f9502dc48a2ccc82f1123bc5bc0a`) and corrects
the novelty scope. The focal terminal mechanism and general failure of
terminal smoothing were already established there; the present extension
is the exact product-source / absolutely-continuous-birth-clock argument
and finite-refresh interface. The mathematical argument audited above
is unchanged. The provenance additions and new version binding were
inspected, and the CHECKED scoped verdict applies to version 1.1 as well.
