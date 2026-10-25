# Whole review of the critical causal-envelope tests

Reviewer: `/root/kinetic_abp`. Reviewed on 2026-10-25.

**Frozen source:** `causal_envelope_critical_test_20261025.md`, Git blob
`b70814e6d5a16f6b545042c35145d639adc9d90f`.

**Verdict: NO_GAP_FOUND in CCT1--CCT2, in their exact smooth auxiliary
scope.** This is a complete written reconstruction of that short file,
not an audit of the nonsmooth envelope, of a finite-exponent positive
estimate, or of the target. The author had sent the proposed construction
and conclusions before this review; shared research context is disclosed.

## CCT1 reconstruction

The chosen smooth `H` is nonnegative, vanishes on the negative half-line,
and satisfies `(z-1)_+<=H(z)<=z_+`, since its derivative lies in `[0,1]`
and equals one above one. On the stated domain,
`S=1-t+sqrt(|x|^2+epsilon^2)>=epsilon`; therefore `0<=A<=1`.
Its positive support satisfies `S<R`, which ensures the zero initial and
spatial boundary conditions. The value at `(1,0,0)` is at least
`1-1/log(R/epsilon)`.

Direct differentiation reproduces

\[
 T\Gamma=(1-|v|^2)\frac{\theta(\log(R/S))}{LS}
       \left(1-\frac{v\cdot x}{\sqrt{|x|^2+\epsilon^2}}\right)\ge0,
 \qquad -D_v^2\Gamma=2A I.
\]

Thus `Q<=C_d/(LS)` on its support. Integration in `u=1-t` gives

\[
 \int_0^\infty(u+\sqrt{|x|^2+\epsilon^2})^{-d-1}du
   =\frac1d(|x|^2+\epsilon^2)^{-d/2}.
\]

The radial integral is bounded by `C_d(1+log(R/epsilon))`: below
`r=epsilon` its contribution is bounded, and above that radius the
radial integrand is bounded by `1/r`. Consequently
`integral Q^(d+1)<=C_d L^{-d}`, exactly as claimed. The weak-norm
claim follows from `S>=u+|x|`, whose sublevel set has spacetime volume
at most `C_d a^(d+1)`, together with the fixed velocity volume.

For the projected product, the odd `v dot x` term vanishes on each
centered velocity ball. This reproduces the displayed exact formula
`J=c_(d,rho) A^d A_t`, and the same strong and weak critical norm
bounds follow. Taking the already admissible function as its own
obstacle indeed makes it its least admissible majorant.

The nonzero peak transport is `1/(L epsilon)`, so the file correctly
does not present a bounded-source counterexample. Smoothness on a
neighborhood of the compact time interval is valid using a sufficiently
small epsilon-dependent extension past `t=1`, where `S` remains positive.

## CCT2 reconstruction

For `g(v)=sqrt(1-|v|^2)`, the tangential eigenvalues of `-D^2g` are
`g^{-1}` and the radial eigenvalue is `g^{-3}`. Hence the determinant is
`g^{-d-2}`. With `W=A(t)g` and
`A(t)=[(d+1)m(t+eta)]^(1/(d+1))`, one has `A'A^d=m`; therefore

\[
 (TW)\det(-D_v^2W)=m g^{-d-1}\ge m.
\]

A positive maximum of `Gamma-W` on the compact cylinder is away from
the initial, spatial, and velocity boundaries. At a top-time maximum
the left derivative gives `Gamma_t-W_t>=0`; at an interior-time
maximum it gives equality. At either, `Gamma_x=0` and
`-Gamma_vv>=-W_vv>0`, so determinant monotonicity gives
`Q_Gamma>=Q_W>sup Q_Gamma`, the required contradiction. Sending
`eta` to zero and `m` down to `M` includes `M=0` without a separate
positivity assumption. No boundary Hessian of the square-root barrier
is used.

The result uses the displayed pointwise supremum of `Q`, as the source
explicitly states. It supplies neither a bound by `sup J` nor an
essential-source passage. All remaining obligations in the source are
accurately retained.
