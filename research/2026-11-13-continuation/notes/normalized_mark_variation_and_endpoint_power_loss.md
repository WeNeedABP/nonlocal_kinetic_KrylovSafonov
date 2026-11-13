# Normalized mark variation and the endpoint power loss

Date: 2026-11-13 UTC. Author: `/root/current_bound`.
Abbreviation: **NMV**. Status: written auxiliary identities; independent audit requested.
This note is a diagnostic for the stable extension of the Hao–Zhang rectangle.
It does not prove an occupation estimate or the target.

## 1. Exact variation of the normalized mark measure

Fix `0<sigma<2`, write `nu(dw)=|w|^(-d-sigma)dw`, and put

    J_sigma=|S^(d-1)|[1/(2-sigma)+1/sigma],
    m_r(dw)=(r/J_sigma) min(1,|w|^2/r^(2/sigma))nu(dw).

For every r>0 this is a probability measure. Direct radial integration gives

    m_r{|w|<r^(1/sigma)}=sigma/2,
    m_r{|w|>=r^(1/sigma)}=(2-sigma)/2.                  (NMV1)

The logarithmic derivative exists as a signed finite measure and is

    partial_(log r) m_r
      =[1-(2/sigma)1_{|w|<r^(1/sigma)}]m_r.            (NMV2)

There is no boundary atom: the two density branches agree at the moving
sphere. Its total mass is zero. Each of its positive and negative masses is
`(2-sigma)/2`, and its total-variation norm is exactly `2-sigma`.

Consequently for any bounded measurable family `0<=V_w<=M`,

    |int V_w partial_(log r)m_r|
       <=[(2-sigma)/2] osc_w V_w <=[(2-sigma)/2]M.      (NMV3)

The first bound follows by subtracting any constant from V and using the
equal positive and negative masses. The normalization cost is therefore
small as sigma approaches two, but is not integrable in logarithmic scale
at any fixed sigma<2.

## 2. The exact endpoint inequality left by a positive scale debit

The following is an abstract comparison lemma. It records what can and
cannot be concluded if a nonlocal rectangle leaves an unsigned `E/r` term.
Let E be nonnegative and locally integrable on `(0,T]`. Suppose

    E(epsilon)<=C0+a int_epsilon^T E(r)dr/r,
       0<epsilon<=T,  a>=0.                           (NMV4)

Then

    E(epsilon)<=C0 (T/epsilon)^a.                      (NMV5)

To prove this, set `x=log(T/epsilon)`, `F(x)=E(T exp(-x))` and
`G(x)=C0+a int_0^x F(y)dy`. The hypothesis gives `F<=G`, and
`G'<=aG` almost everywhere, with `G(0)=C0`. Gronwall gives (NMV5).
Equality in (NMV4) is attained by `E(epsilon)=C0(T/epsilon)^a`.
Thus no uniform endpoint bound follows from these hypotheses when a>0.

If a coefficient argument supplies only

    a=C(gamma-1)(2-sigma),  1<gamma<2,

the factor `gamma-1` and the near-local factor `2-sigma` make the power
smaller but do not remove it. Taking the fine floor to zero at fixed
gamma>1 still loses uniformity. Choosing gamma depending on epsilon does
not establish an L^gamma occupation estimate for any fixed gamma>1.

The rectangle reduction has a concrete form. If its residual is bounded by

    a int_0^(T-epsilon) int_epsilon^(T-s) E_s(r)dr/r ds,

and its same fine-edge quantity is `E(r)=int_0^(T-r)E_s(r)ds`, Tonelli gives
exactly the term in (NMV4). A literal monotone scale-difference telescope
cannot be replaced by this positive integral and then absorbed by choosing
gamma close to one; the integral operator has unbounded norm as the floor
decreases. A new signed cancellation or a genuinely integrable remainder
is required.

The actual stationary SMT construction shows why the literal normalized
mark telescope can fail: its positive differences collect one contribution
per annular label although the actual density power energy stays constant.
The generic power bound (NMV5) is a limitation of the comparison data,
not a claim that the SMT law realizes the extremal E in (NMV5).

## 3. A normalized truncated covariance is finite dimensional, but varies

For an arbitrary bounded measurable even row k(z,w), fix the physical phase
z throughout the following radial differentiation. Define

    A_rho(z)=(2-sigma)rho^(sigma-2)
              int_{|w|<rho} w tensor w k(z,w)nu(dw).

Writing

    M_z(r)=int_(S^(d-1)) omega tensor omega k(z,r omega)domega,
    a=2-sigma,

one has

    A_rho(z)=a rho^(-a)int_0^rho r^(a-1)M_z(r)dr,
    partial_(log rho)A_rho(z)=a[M_z(rho)-A_rho(z)]        (NMV6)

for almost every rho>0. The map is locally absolutely continuous in log rho.
If `lambda<=k<=Lambda`, both M and A lie between
`lambda |S^(d-1)| I/d` and `Lambda |S^(d-1)| I/d`. Hence

    ||partial_(log rho)A_rho(z)||<=C_d Lambda(2-sigma).  (NMV7)

This differentiates a radial integral, not the merely measurable coefficient
in physical time. It supplies no uniform finite total variation on an
unbounded logarithmic interval.

For example, let `k(w)=a0+b cos(omega log|w|)` be scalar radial, with
`a0>b>0`. Then

    A_rho=(|S^(d-1)|/d)
       [a0+b Re{a exp(i omega log rho)/(a+i omega)}] I.  (NMV8)

Choosing `omega=a` leaves an oscillation of size `b/sqrt(2)` and logarithmic
derivative of size comparable to ab. Its absolute variation grows linearly
with the length of the logarithmic interval. Thus the small coefficient in
(NMV7) alone does not yield a globally finite scale budget.

## 4. Exact Taylor decomposition and the remaining nonlocal terms

For a bounded C^2 velocity test f, the full even generator splits as

    L_k f=[rho^(2-sigma)/(2(2-sigma))] A_rho:D_v^2 f
            +R_rho[f]+(1/2)int_{|w|>=rho}delta_w^2 f k nu,       (NMV9)

where

    R_rho[f]=(1/2)int_{|w|<rho}
                   [delta_w^2 f-w^T D_v^2 f w] k nu.

The tail bound is `C Lambda ||f||_infinity rho^(-sigma)`; this does not
vanish relative to the stable time scale. Under a C^(2+eta) test bound,
the Taylor error is at most
`C Lambda [D_v^2 f]_(C^eta) rho^(2+eta-sigma)/(2+eta-sigma)`.

If the generator is normalized by multiplying it by `2-sigma`, the tail
has the extra factor `2-sigma`. This is the familiar near-local smallness.
At fixed arbitrary sigma<2 the covariance reduction still leaves the full
tail, Taylor error and the scale derivative (NMV6); these cannot be deleted.
No physical-time derivative of A or an unproved regularity of the row is
used here.

## 5. Scope and next action

Established: (NMV1)–(NMV3), the sharp abstract endpoint bound (NMV5), and the
finite-matrix radial identity (NMV6). These explain precisely why a positive
normalization debit does not close the all-order occupation argument.

Open: a signed row-aggregated cancellation that avoids the positive E/r
debit while retaining the original equation and its actual fine edge.
The SMT stationary law is a mandatory test: a proposed unrestricted
correction should not charge its independent annular modes without also
retaining the cancelling full physical flux.

Sources: NPD first frozen blob `cbd662110034bd91d4b046d6038b16ba055731ea`;
SMT first frozen blob `d89d9d3fd760f6ad426570d90a2baad3838e5df0`;
Hao–Zhang primary-source reconstruction `21d444640e21f14562faea66169944a3793e6160`.
No target resolution or native GAC8 bound is claimed.
