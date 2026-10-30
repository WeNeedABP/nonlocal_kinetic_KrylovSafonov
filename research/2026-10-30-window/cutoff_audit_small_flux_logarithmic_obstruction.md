# Independent audit of the overlap / small-current logarithmic obstruction

Date: 2026-10-30. Auditor: /root/fixed_cutoff.

Reviewed source:
`root_small_flux_logarithmic_obstruction.md`, exact git blob
`ff06da7719c8210980c8f76bf262dae8c7f1e1bf`.

**Verdict: NO_GAP_FOUND in the stated finite-first-moment theorem and its
conditional sharp-law application.** The theorem supplies a quantitative
lower bound on the total variation of the spatial current; it does not
supply a reduction making that current small.

## 1. Continuity equation and first moments

For equal finite masses, the unnormalized Kantorovich--Rubinstein cost is
the appropriate W1. Testing the weak continuity equation with bounded
smooth 1-Lipschitz functions, then approximating bounded Lipschitz tests,
gives the transport bound between almost every two times. Narrow
continuity supplies the stated representatives at every time. Truncated
distance functions also give

    integral |x| dmu_i(t) <= integral |x| dmu_i(s)
                               + integral_s^t |j_i(r)| dr.

Consequently the time average has a finite first moment; this does not
require a separate unmentioned integrability hypothesis on the moments
of mu_i(t). The same estimate implies W1 continuity of the curve and
absolute continuity with upper gradient |j_i(t)|(R^d).

Tonelli's theorem gives the exact averaging coefficient

    (1/T^2) integral_0^T integral_0^T
                     1_{min(s,t)<r<max(s,t)} ds dt
        = 2r(T-r)/T^2 <= 1/2.

Thus the A/2 cost in SFO3.2 is correct. Keeping A in the theorem is a
deliberate weakening; the proof in fact also yields
`A >= 2 n exp(-K/n)` in the displayed metric and normalization.

## 2. Measurable gluing

For each i, the target marginal mu_i(t) is W1-continuous, hence Borel.
The set of couplings with the fixed source marginal bar_mu_i and target
mu_i(t) is weakly compact. Lower semicontinuity of the nonnegative
distance cost yields an optimal plan. Its optimal-value function is
W1-continuous in the target, so the optimal-plan graph is Borel; the
usual measurable-selection and probability-kernel disintegration apply
on these Polish spaces. Epsilon-optimal plans would suffice as well.

Restricting the source marginal of each chosen plan by the same measure
q <= bar_mu_i is legitimate even when q is singular. If q=h_i bar_mu_i,
the restricted plan is h_i(y) times the original plan, with h_i in [0,1].
The two restricted kernels can be conditionally multiplied over q.
Their glued marginal at time t has mass exactly m, each terminal
marginal is a submeasure of mu_i(t), and the triangle inequality gives
SFO3.1. Measurability in t permits integration against dt/T. Both time
coordinates remain exactly t, so the spacetime metric incurs no time
cost.

## 3. Bad-mass removal and Jensen

The good-prior densities f_i=deta_i/dM_i take values in [0,1]. Multiplying
the equal-time coupling by f_0 f_1 produces marginals dominated by the
eta_i. The mass removed is at most the sum of the two bad masses, because
`1-f_0 f_1 <= (1-f_0)+(1-f_1)` and the original marginal measures are
submeasures of M_i. Rescaling excess retained mass down to n preserves
all domination and cost bounds.

The function `ell -> max(-log ell,0)` is convex on the positive half-line
and has value +infinity at zero. Jensen therefore gives the exact lower
bound `n log^+(n/cost)`. If cost=0, the mass-n plan is supported on the
diagonal and contradicts a finite K directly. Otherwise the two cases
A<n and A>=n prove the displayed theorem without an omitted positive
part or an incorrect mass normalization.

## 4. Scope of the sharp-law interface

When the immutable label is base-readable, the velocity current
disintegrates as j_i=chi_i j wherever absolute velocity flux is locally
integrable. Therefore the sum of tagged current variations equals the
untagged variation. Global integrability is a separate condition; SFO
states it explicitly and gives the valid sigma>1, finite-initial-moment
example. The local all-order statement is not inferred.

UTM supplies common time-erased spatial mass for two initial tagged
subensembles with positive mass in a common controlled compact set and
a sufficiently long fixed observation interval. GJL's logarithmic
budget transfers to the observation subpriors with bounded velocity and
bounded receiver count by the displayed deterministic domination
constant. These restrictions do not assert a changed actual process.
Choosing their tails uniformly is necessary in any sequence application
and is explicitly retained in SFO5.

## 5. Inherited-priority check

Read the complete inherited `finite_label_flux.md`, git blob
`fed3e4d50ee960f635f5acbc844901ab57a3c132`, at the pinned repository head.
Its FLF theorem controls the signed transport defect produced by adding
a two-valued velocity label to a Gaussian observation, using bounded
conditional label entropy. It does not contain the W1-to-time-average
estimate, overlap gluing, or all-partial-coupling logarithmic lower
bound proved in SFO. Its continuous-noise and small-flux limitations are
compatible with the exact limitations retained here.

No claim of a solution of the unrestricted kinetic Holder target
follows from this audit. A concrete transformation preserving overlap,
the good-prior logarithmic constant, and the decoder while forcing the
total current variation small remains to be constructed.
