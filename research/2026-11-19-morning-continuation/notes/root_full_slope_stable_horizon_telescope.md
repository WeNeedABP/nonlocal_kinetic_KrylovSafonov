# A stable observer over all kinetic slopes with an exact horizon telescope

Date: 2026-11-19 UTC. Author: `/root`.
Identifier: **SLO32**, version 1.
Status: written auxiliary proof, awaiting independent review. This changes the
observer. It is not a proof of a native history sign or of the target estimate.

## 1. Question and relation to the saved obstruction

HCO31 (`research/2026-11-18-late-continuation/notes/root_stable_horizon_convolution_order_obstruction.md`,
blob `d065bb537ecbce9968c9ec7150cf27f473242eae`) proves that the ordinary
kinetic stable horizon cannot absorb an increase of its earlier noise intensity
in independent convolution order. HCA31 retains a useful approximate comparison
but its error has not been summed through all logarithmic ages. The local
Hao--Zhang rectangle is reconstructed in
`research/2026-10-30-second-window/age_hao_zhang_primary_rectangle_reconstruction.md`,
blob `21d444640e21f14562faea66169944a3793e6160`; no theorem from that source is
imported here.

The obstruction depends on the observer's changing slope support. This note
constructs a different stable observer with the same slope support at every
positive age. It proves exact amplitude absorption and its logarithmic
telescope, and retains the resulting extra physical-clock generator.

## 2. Full slope measure and precise scaling

Fix `d>=1`, `0<sigma<2`, `epsilon>0`, `a>0`, and `m>1+sigma`. Write

    nu(dw)=|w|^(-d-sigma)dw,
    D_u w=(u w,w),
    rho(z)=(1+z^2)^(-m/2).

For `r>0` define the symmetric phase Levy measure

    M_r^a(E)=a r^epsilon int_R rho(u/r)
                     int_R^d 1_E(D_u w)nu(dw)du.                 (SLO1)

This is a genuine Levy measure: integrating `min(1,|D_u w|^2)` in w gives
`C(1+u^2)^(sigma/2)`, and the remaining u integral is finite by
`m>1+sigma`. Let `K_r^a` be its centered symmetric stable probability law.
With the stable normalization constant `c_(d,sigma)>0`, its exponent is

    Psi_r^a(xi,eta)=a c_(d,sigma) r^(1+epsilon)
                     int_R rho(z)|eta+r z xi|^sigma dz.          (SLO2)

The integral in (SLO2) is continuous, positive away from zero, and homogeneous
of degree sigma in `(r xi,eta)`. Positivity follows because a linear function
`eta+z r xi` cannot vanish for almost every z unless both vectors vanish.
Compactness of the Euclidean unit sphere therefore gives constants `0<c<C`
depending only on `(d,sigma,m)` such that

    c a r^(1+epsilon)(|eta|^2+r^2|xi|^2)^(sigma/2)
      <=Psi_r^a<=
    C a r^(1+epsilon)(|eta|^2+r^2|xi|^2)^(sigma/2).                (SLO3)

In particular Fourier inversion gives a bounded smooth density: every
polynomial times `exp(-Psi_r^a)` is integrable. Its exact distributional
scaling is

    K_r^a = Law(a^(1/sigma) S_r Z),
    S_r=diag(r^(1+(1+epsilon)/sigma) I_d,
             r^((1+epsilon)/sigma) I_d),
    Z~K_1^1.                                                     (SLO4)

This is a narrower fine observation than the ordinary kinetic stable copy.
Its velocity scale is `r^((1+epsilon)/sigma)`, not `r^(1/sigma)`.
In dimensions d>1 the Levy measure is still supported on pairs of parallel
vectors; no ambient angular density or source-law density is asserted.

## 3. Exact independent convolution ordering, including necessity

For `R>=r`, monotonicity of rho gives

    M_R^a >= (R/r)^epsilon M_r^a.                               (SLO5)

Consequently, if `1<=kappa<=(R/r)^epsilon`, the difference
`M_R^a-kappa M_r^a` is a nonnegative symmetric Levy measure and

    K_R^a = K_r^(kappa a) * J_(r,R,kappa)                        (SLO6)

for its stable probability law J. Every physical mark magnitude remains
present; there is no truncation error.

Conversely (SLO6) is impossible if `kappa>(R/r)^epsilon`, even if the proposed
convolution factor is not assumed infinitely divisible. Its unique
characteristic quotient would be `exp(-F)` with
`F=Psi_R^a-kappa Psi_r^a`. A probability quotient first forces `F>=0`.
Homogeneity then implies `exp(-tF)` is a characteristic function for every
`t>0`, by dilation of the supposed factor. For every nonnegative smooth test
phi supported away from zero, Fourier inversion and dominated convergence
give

    lim_(t down to0) t^(-1) int phi dJ_t
       =int phi d(M_R^a-kappa M_r^a).                            (SLO7)

The justification is the same direct calculation as HCO31: `F<=C|zeta|^sigma`,
`phi(0)=0`, the rapidly decreasing Fourier transform, and the quadratic cosine
bound at small marks. The ratio of the two slope weights is

    (R/r)^epsilon rho(u/R)/rho(u/r),

which tends to `(R/r)^epsilon` as u tends to zero. If kappa is larger, it is
strictly smaller than kappa on an open interval of slopes about zero. An
ambient nonnegative test near `(u_0 w_0,w_0)`, `w_0!=0`, with support restricted
by `x dot v/|v|^2` to that interval, has strictly negative right side in
(SLO7). This contradicts its nonnegative left side. Thus the condition in
(SLO5) is sharp.

## 4. A genuine logarithmic telescope for frozen convex potentials

Fix a finite positive prior mu and a finite signed or vector measure eta
absolutely continuous with respect to mu, with `|deta/dmu|<=M`. Fix
`1<gamma<2`, and use the jointly convex perspective-type function

    Phi_gamma(p,q)=|q|^2 p^(gamma-2), p>0,
    Phi_gamma(0,0)=0.

The zero-set convention is the continuous convex closure on `|q|<=M p`;
no strict positivity assertion for the observed density is needed.

Set `V_a(r)=int Phi_gamma(mu*K_r^a,eta*K_r^a)`. The value is finite and
bounded by `M^2 int (mu*K_r^a)^gamma`; bounded density and finite mass suffice.
Joint convexity and Jensen under any common probability convolution show
that V cannot increase after that convolution. For `kappa>1` choose

    L>=kappa^(1/epsilon).

The same-age amplitude semigroup and (SLO6) give

    0<=V_a(r)-V_(kappa a)(r)<=V_a(r)-V_a(Lr).                    (SLO8)

Therefore, for `0<delta<H`,

    int_delta^H [V_a(r)-V_(kappa a)(r)] dr/r
      <=int_delta^(L delta) V_a(r)dr/r
          -int_H^(L H) V_a(r)dr/r
      <=log(L) V_a(delta).                                      (SLO9)

The identity between the two differences of integrals is exact even when
the intervals overlap. The second inequality uses nonnegativity and horizon
monotonicity. The prior and coefficient measure are FIXED throughout this
calculation. Changing a mark-indexed numerator with r or physical time
would create a different obligation; (SLO9) does not erase it.

This removes HCA31's accumulated approximate-convolution error for this
changed observer. It is an auxiliary potential statement and makes no
claim of an L^gamma density for an arbitrary original phase occupation law.

## 5. The extra physical-clock generator is explicit and material

Differentiating the positive slope weight gives

    partial_r[r^epsilon rho(u/r)]
       =r^(epsilon-1)g(u/r),
    g(z)=[epsilon+m z^2/(1+z^2)]rho(z)>0.                        (SLO10)

Thus `partial_r K_r^a=a G_r K_r^a`, where G_r is the full stable generator
with Levy measure

    r^(epsilon-1) int_R g(u/r)(D_u)_*nu du.                     (SLO11)

The derivative is justified by its integrable `1+|u|^sigma` majorant on any
compact positive-age interval. It has jumps along ALL slopes, not just r.

For an actual physical law `dX=V dt`, even velocity row q, horizon `T` and
`r=T-t`, observe `(X+rV,V)` with independent noise `K_r^a`. Free transport
cancels the derivative of `rV` exactly. Its formal smooth population
equation (or the weak equation tested against a compact smooth function) is

    partial_t P= int L_(q(z,.),D_r) K_r^a(.-Xi_r z) dmu_t(z)
                         -a G_r P,                              (SLO12)

with any true source/removal terms retained separately. For a constant row
the first term is the physical generator along the SINGLE slope r. The
negative copy generator is (SLO11), supported on a continuum of slopes.

For every a>0 there is no domination of its Levy measure by the physical
`q nu` measure along `D_r`, even for a constant strictly positive row:
choose a nonnegative test supported near a slope u different from r and
away from zero. Its physical integral is zero and its copy integral is
positive. Hence the old estimate `D_copy<=D_q/8` does not transfer by
choosing a small amplitude. There is a genuinely additional receiving
current, not a harmless remainder hidden in (SLO9).

At the quadratic energy level the same distinction is visible on the
bounded plane wave `exp(i xi dot(x-r v))`, `xi!=0`: every physical D_r
increment is zero, whereas the all-slope copy symbol is strictly positive.
This is an auxiliary test of generator domination, not a native solution.

## 6. Current conclusion and next test

SLO1--9 give a new exact observer and logarithmic convolution telescope at
all dimensions and strictly nonlocal orders. SLO10--12 display precisely
why this alone does not close the original entropy or Krylov argument.
Next test: derive a source-sensitive comparison for the all-slope copy
production on an actual native history, retaining its full marked directions
and both physical-time faces. A useful proof must also use one fixed
coefficient potential or explicitly pay its mark/age variation. Neither
generic phase-density regularity nor a pointwise physical/copy domination is
assumed.
