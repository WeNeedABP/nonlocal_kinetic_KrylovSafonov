# Independent audit of finite-grid Fourier approximation and its scope obstruction

Date: 2026-11-16 UTC. Reviewer: `/root`.
Verdict: **CHECKED / NO_GAP_FOUND** in FGA v1.

Source: `../notes/fourier_finite_grid_approximation_and_variation_scope.md`,
blob `471b421afb3272fb4cb46fcc5f8a70747142b119`.
I read the whole note and reconstructed both arguments. FMP v1,
`f61c863c3375a4b1fafcf8c65dceda872340ddc6`, retains my separate complete
audit `0b02deaf61f031ad5797c7af79dff6864a9435e5`. RFC26's spatial-column
estimate retains its separate scope and version-bound review; FGA does
not improve that theorem's contrast threshold.

## 1. Reserve-preserving finite grids

The finite cells are fixed in frequency space, independent of physical
time and mark. Integration of the complex bounded multiplier against
the Borel subprobability kernel gives measurable coefficients. Their
absolute values sum to at most one, including at zero coefficients.
Evenness in the mark survives. The atomic representation with atom
mass equal to the coefficient's modulus and phase equal to its unit
complex direction is therefore legitimate; merging repeated atoms
preserves the bound.

The error estimate FGA4 is uniform on each fixed compact phase set.
The mesh term uses only the phase radius times the mesh width, and
the omitted frequency tail tends to zero for each fixed time/mark
because its measure is finite. No integrability of frequency size
is required. The individual state Lipschitz constant is finite and
at most epsilon R_n; it need not remain bounded with n.

The physical generator error tends to zero uniformly on compact phase
sets at each physical time, by the integrable paired-test bound
`C min(|w|^2,1)`. This includes both small and large physical marks.
Timewise dominated convergence is legitimate despite merely Borel
time dependence. The transport part is unchanged and is bounded for
each compactly supported smooth test.

Uniform stable increment and maximal estimates provide tightness for
every tight family of initial laws. The position integral is continuous
under the relevant cadlag convergence, using bounded path ranges on
finite intervals; no initial or tail first moment is inserted. In a
Skorokhod realization, at almost every physical time the states converge
inside a common sample-dependent compact set. Compact-uniform generator
convergence and the fixed-time continuity of the limiting generator
therefore identify the time integral. The no-fixed-time-jump estimate
permits passing deterministic-time martingale identities. FMP uniqueness
then identifies every subsequential limit, including weakly converging
initial probability laws. This is convergence for a fixed represented
row, not a uniform rate over all such rows.

The stated fixed-time spatial characteristic convergence and annular
Fatou passage follow. FGA8 is a valid example with a single Fourier
atom for each nonzero mark, even though its frequency and individual
markwise Lipschitz constants diverge as the mark tends to zero.

## 2. Fixed pointwise contrast does not control Fourier variation

I checked the polynomial recursion by induction. The two frequency
blocks are disjoint, all coefficients are plus or minus one, and the
sum of the two squared moduli doubles on the unit circle. Multiplying
P_n by exp(ix) removes its constant frequency before taking the real
part. Hence the normalized real polynomial has absolute value at most
one and exactly 2N nonzero Fourier atoms, each of magnitude
`1/(2 sqrt(2N))`. Their total variation is `sqrt(N/2)`.

The lower bound does not depend on choosing that displayed Fourier
representation. Symmetrizing a finite complex representing measure
preserves its real Fourier transform and cannot increase its total
variation. Cesaro averaging against an integer frequency converges to
the mass of that atom by dominated convergence of the sinc kernel.
It must also equal the corresponding trigonometric Fourier coefficient.
Thus any finite measure representation has all the forced lattice
atoms. Pushing a full phase-frequency measure to the first spatial
coordinate cannot increase variation, so additional velocity or
noninteger frequency coordinates do not evade the conclusion.

For a different baseline A, the forced zero atom contributes
`|a0-A|` in addition to the nonconstant variation. The strict reserve
requires `|a0-A|+epsilon sqrt(N/2)<A`. The maximum possible value of
`A-|a0-A|` is a0, attained when A>=a0. Therefore
`epsilon sqrt(N/2)>=a0` excludes every such strict-reserve
representation, as asserted. Equality also fails because the reserve
is strict.

## 3. Exact implications and limits

No mathematical correction was requested. The first result permits
finite frequency-grid approximations inside the existing representation
class with unchanged reserve and actual-law convergence. The second
shows that pointwise ellipticity alone cannot put arbitrary smooth rows
in that class, even after changing their Fourier representation or
baseline. The example is scalar in the physical mark and supplies no
classical-solution counterexample. These facts neither contradict the
older general small-contrast Holder result nor close the arbitrary-
contrast target.
