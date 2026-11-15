# Root audit of real-space nonconcentration and kinetic rescaling

Date: 2026-11-15 UTC. Reviewer: `/root`.
Status: **CHECKED / NO GAP FOUND at the stated finite-row scope**.

Full source reviewed:
`../notes/lag_real_space_nonconcentration_and_kinetic_rescaling_closure.md`,
Git blob `ab4f2535159c194c7d61fa66488c0eb59b669efc` (QFR v1).
Root contributed to QFO's quantitative idea and checked its positive-kernel
conversion, so this extension review is disclosed as collaborative with
that supporting argument. QFO itself has the fresh independent audit
`39459250541cf21f11c08d29bab48c12318ad923`.

The complete FIO common-budget proof uses vector norm estimates, the
finite affine clock, and a one-dimensional affine age-slab length.
It requires no lattice at that stage. For real output k and arbitrary
real prefix S, the final dichotomy is still exhaustive: either
|S|>=|k|/2, giving the inverse-frequency time integral, or
|k+S|>=|k|/2, giving exponential decay. A lattice sum is unnecessary
for this single-frequency assertion. Constant phase offsets contribute
only unit complex factors to individual signed words. Consequently
the quantitative fixed-order estimate and the actual geometric Fourier
tail apply to exactly the displayed real-space row.

The positive tensor sinc-squared kernel has mass independent of N,
height comparable to N^d near zero, and bounded Fourier transform
supported in a box of volume O(N^d). Positivity bounds a ball mass
by N^(-d) times its convolution. Fourier inversion and Cauchy--Schwarz
therefore give N^(-d) times the Fourier-energy integral, exactly as
in QFR4. The low-frequency contribution has volume O(N^(d/2)); the
remaining box uses the single-frequency estimate. No spatial density
or discrete-frequency counting is smuggled into this real-space step.

Substitution of t=t_0+r^sigma s, x=x_0+r^(1+sigma)y+r^sigma s v_0,
and v=v_0+r u in each phase cancels the two terms involving
r^sigma s xi.v_0. The remaining frequency, velocity coefficient and
constant phase are precisely QFR's xi', zeta' and theta'. The stable
measure scaling cancels the physical time scaling. Mark evenness,
disjointness and finite union intensity persist, and a_0, epsilon
are unchanged. Thus the claimed class is genuinely closed under these
kinetic changes of scale and base point.

The restarted bound follows by choosing r=tau^(1/sigma), applying the
unit positive-age-strip estimate to the actual transformed row, and
restoring physical time. It is conditional on an actual deterministic
restart, with the same Markov row and no replacement continuation.
Arbitrary finite positive initial mixtures are already covered by the
uniform initial-measure version. The source correctly retains all
scope restrictions: ball nonconcentration is not arbitrary-set absolute
continuity, overlap, total-variation smoothing, or the target theorem.
