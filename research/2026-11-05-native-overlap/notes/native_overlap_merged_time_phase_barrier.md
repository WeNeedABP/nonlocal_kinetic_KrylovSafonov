# A merged time–phase barrier with a globally decaying native source

Date: 2026-11-05. Author: `/root/native_overlap`.

Claim status: **WRITTEN AUXILIARY PROOF; independent audit requested.**
This improves the source in the FLR/LPB native reduction. It does not prove
finite-height spatial overlap or resolve the unrestricted Hölder target.

## 1. Exact input and scope

Write `sigma=2s` and `nu(dq)=|q|^(-d-sigma)dq`. The original increment-even
rows obey `lambda<=k(t,x,v,q)<=Lambda`, and

\[
 L_k f=\frac12\int\delta_q^2f\,k\,\nu(dq),\qquad
 T=\partial_t+v\cdot\nabla_x.
\]

This note uses the **same original classical native fields and full receiving
values** as NCI and FLR; it changes only the explicit positive barrier added
to their normalized deficits. The assumptions are the fixed-tuple failure
reduction in those sources, not an extra premise on the target kernel.

Read and retained versions:

| Input | Exact source blob | Used part |
|---|---|---|
| `../../2026-11-04-window/core_log_power_positive_native_barrier.md` (LPB) | `c591ecec4c62239a4c9f26567af3cba1280250a2` | Range domination, the full absolute radial estimate LPB7, and the native exterior order. |
| `../../2026-11-04-window/challenge_audit_log_power_native_barrier.md` | `05403f5d6c99830f5b9d2f98d6de5ce6f2790b99` | Written reconstruction of those LPB statements. |
| `../../2026-11-04-window/root_native_classical_failure_interface.md` (NCI) | `c45d18bd327ed2d39805ddb4a85b829cb6dd9aa8` | Native local sharp seminorm, original rows, actual Borel far receivers, and the classical/exterior diagonal. |
| `../../2026-11-04-window/challenge_native_finite_locus_reduction.md` (FLR) | `9b1d427185a693d19b7930ff652bf8a839cddb37` | Common epigraph extraction, time synchronization, and exact finite-level separation. |

The notation `../../2026-11-04-window/` is relative to this note's `notes/`
directory. These sources remain unchanged.

## 2. Definition and range domination

For `0<gamma<sigma` and `r>=1`, set

\[
 \mathcal L_\gamma(r)=\frac{r^\gamma-1}{\gamma}.
\]

Take the same small-alpha range as LPB:

\[
 0<\alpha<\min(1/4,\sigma/8),\qquad \gamma=2\alpha.
\]

For `t>=0`, define

\[
 r_t=(2+t)^{1/\sigma},\qquad
 y=\frac{x-tv}{1+t},\qquad
 R_t=\bigl(r_t^2+|y|^2+|v|^2\bigr)^{1/2},
 \qquad
 \Psi_\alpha=1+\mathcal L_{2\alpha}(R_t).                 \tag{MTP1}
\]

The time radius is **inside the same radial expression** as the phase
variables. Its limiting barrier is

\[
 \Psi_0=1+\log R_t.                                     \tag{MTP2}
\]

The convergence is smooth on every fixed spacetime/phase compact, and
`Psi_alpha>=Psi_0>=1`. On any fixed time strip, bounded sublevels of
`Psi_0` are compact in phase. Indeed `|v|<=R_t` and
`|x|<=(1+t)|y|+t|v|<=(1+2t)R_t`.

Let `Rhat=(1+|y|^2+|v|^2)^(1/2)` be LPB's phase radius. Since `r_t>=1`,
we have `R_t>=r_t` and `R_t>=Rhat`. The function `L_gamma` is
nonnegative and increasing on `[1,infinity)`. Therefore the old LPB
barrier satisfies

\[
 \Phi_\alpha
 =1+\mathcal L_{2\alpha}(r_t)+\mathcal L_{2\alpha}(\widehat R)
 \le 1+2\mathcal L_{2\alpha}(R_t)
 \le 2\Psi_\alpha.                                    \tag{MTP3}
\]

Thus every range-domination estimate `Q_alpha<=C Phi_alpha` used in LPB
also holds as `Q_alpha<=2C Psi_alpha`. In particular, **one fixed structural
constant K**, independent of the finite horizon and small alpha, makes

\[
 h_{j,0}=W_j/\alpha_j+K\Psi_{\alpha_j},\qquad
 h_{j,1}=(1-W_j)/\alpha_j+K\Psi_{\alpha_j}               \tag{MTP4}
\]

nonnegative with the stronger bound

\[
 h_{j,i}\ge\Psi_{\alpha_j}\ge\Psi_0\ge1.                \tag{MTP5}
\]

Here and below the original classical index is chosen as in LPB, **after**
the required fixed-alpha exterior radius. For clarity, on a fixed time
strip the native original field has the bound
`|W_j|<=C_H(1+|x|+|v|)^alpha_j`. Meanwhile `R_t` is comparable, with
fixed-strip constants, to `1+|x|+|v|` at infinity and
`alpha_j Psi_alpha_j` grows as `R_t^(2alpha_j)/2`. Consequently the
fixed coefficient `(K-1)alpha_j Psi_alpha_j` dominates the actual original
exterior after an adequately large radius, for each fixed alpha. Inside
that radius the native range bound and the approximation error establish
(MTP5). The radius may be exponential in `1/alpha`; no claim of a uniform
radius is made. No exterior value is changed.

## 3. Full velocity curvature bound

The elementary LPB7 estimate says, uniformly for `m>=1`,
`0<gamma<=gamma_0<sigma`, and `z in R^d`,

\[
 \int_{\mathbb R^d}
 \left|\delta_q^2\mathcal L_\gamma
       \bigl((m^2+|z|^2)^{1/2}\bigr)\right|\nu(dq)
 \le C(m^2+|z|^2)^{(\gamma-\sigma)/2}.                   \tag{MTP6}
\]

This is a full absolute integral, including every far mark. Its constant
does not grow with `m` or as `gamma` tends to zero. The proof in LPB splits
at half the source radius, uses the Hessian on the inner ball, and uses
the uniformly locally integrable logarithmic receiver singularity after
scaling the exterior. No coefficient derivative occurs.

We apply it at each fixed `(t,x)`. Put `theta=t/(1+t)` and `X=x/(1+t)`.
Then

\[
 R_t^2
 =(1+\theta^2)\left|v-\frac{\theta X}{1+\theta^2}\right|^2
       +r_t^2+\frac{|X|^2}{1+\theta^2}.                 \tag{MTP7}
\]

Thus, in (MTP6), use
`z=sqrt(1+theta^2)(v-theta X/(1+theta^2))` and
`m^2=r_t^2+|X|^2/(1+theta^2)>=r_t^2>=1`.
The actual velocity increment changes `z` by
`sqrt(1+theta^2)q`; its stable measure dilation is
`(1+theta^2)^(sigma/2)<=2^(sigma/2)`. Consequently

\[
 \int|\delta_q^2\Psi_\alpha(t,x,v)|\nu(dq)
 \le C R_t^{2\alpha-\sigma}
 \le C r_t^{2\alpha-\sigma}
 =C(2+t)^{2\alpha/\sigma-1}.                             \tag{MTP8}
\]

The middle inequality uses `2alpha<sigma`, so its exponent is negative.
For every original admissible row, literally,

\[
 |L_k\Psi_\alpha|
 \le C\Lambda(2+t)^{2\alpha/\sigma-1}.                  \tag{MTP9}
\]

## 4. Exact transport and the decaying source

The normalized phase variable satisfies `T y=-y/(1+t)`, while `T v=0`.
Differentiating (MTP1) gives the exact identity

\[
 T\Psi_\alpha
 =R_t^{2\alpha-2}
       \left(r_t r_t'-\frac{|y|^2}{1+t}\right).          \tag{MTP10}
\]

Since `2alpha<2`, discarding only the nonpositive second term and using
`R_t>=r_t` gives

\[
 T\Psi_\alpha
 \le r_t^{2\alpha-2}r_t r_t'
 =\frac1\sigma(2+t)^{2\alpha/\sigma-1}.                 \tag{MTP11}
\]

Together, (MTP9) and (MTP11) prove

\[
 (T+L_k)\Psi_\alpha
 \le C(2+t)^{2\alpha/\sigma-1}                           \tag{MTP12}
\]

uniformly in the horizon, phase, admissible original row, and displayed
small-alpha range. The constant depends only on the fixed structural
tuple and the fixed choices in LPB.

Choose the native classical index at each alpha so that the original
source divided by alpha tends to zero on every selected source compact.
Then the fields in (MTP4), on those actual source compacts, obey

\[
 T h_{j,i}+L_{k_j}h_{j,i}
 \le C(2+t)^{2\alpha_j/\sigma-1}+o_j(1).                 \tag{MTP13}
\]

The same row, the same `W_j`, and the same full receiving values occur
on both sides of this calculation. The operation does not create a new
law or a new kernel. The barrier contributes a full absolutely
integrable curvature term, so no positive far-tail passage is hidden
in (MTP13).

## 5. Consequence for the synchronized native epigraph limits

Use (MTP4) in place of the LPB positive fields in FLR. The lower bound
(MTP5) supplies uniform compactness of fixed-height phase sets on
every fixed time strip. The source cap in (MTP13) is bounded on each
such strip, so FLR's short-time finite-level synchronization proof
still applies. Choose one common subsequence for both colors and,
if desired, a diagonal over successively larger finite horizons.

The resulting extended lower-semicontinuous limits satisfy, at finite
lower contacts in the same patched-test sense as FLR,

\[
 h_i\ge\Psi_0,\qquad
 T h_i+\mathcal M^- h_i\le\frac{C}{2+t}.                 \tag{MTP14}
\]

The passage is exactly FLR's one: the native classical index is chosen
after fixed source/receiving compacts, the near ball is evaluated on
the lower test, finite-annulus positive curvature passes by Fatou,
and the outer radius is increased afterwards. On every fixed horizon
the right side of (MTP13) converges uniformly to `C/(2+t)`.

The old exact finite-level separation survives unchanged:

\[
 \rho_0(z_0,z_1)\ge e^{-(m_0+m_1)}
 \quad\text{if}\quad
 h_0(t,z_0)\le m_0<\infty,
 \quad h_1(t,z_1)\le m_1<\infty.                         \tag{MTP15}
\]

Indeed both added barriers are nonnegative, so the complementary
deficit inequality used in FLR4 is unchanged; the sharp native
seminorm error is still chosen `o(alpha_j)`. Finite lower contacts
still pay their actual receiving fiber.

For each **fixed** finite `H`, the source integrates to

\[
 \int_0^H\frac{C}{2+t}\,dt
 =C\log\frac{2+H}{2}.                                  \tag{MTP16}
\]

This is a genuinely logarithmic limiting source budget. The order
matters: at positive alpha the exact integral is

\[
 C\frac{\sigma}{2\alpha}
 \bigl((2+H)^{2\alpha/\sigma}-2^{2\alpha/\sigma}\bigr).
                                                               \tag{MTP17}
\]

It tends to (MTP16) when alpha tends to zero at fixed `H`. There is no
uniform-in-all-H logarithmic bound at fixed alpha, and no simultaneous
`H=H_j` diagonal has been justified by this note. A later large-horizon
argument must either work with the already constructed limiting fields
or state and check its exact order of native parameters.

## 6. What this changes, and what it does not

The earlier LPB limiting source was bounded by
`C[(2+t)^(-1)+Rhat^(-sigma)]`; its spatial term need not decay in time.
The merged radial mass replaces that bound by the globally decaying
`C/(2+t)` while keeping structural `K`, positivity, original receiving
values, and exact separation. In particular, the global-minimum and
receiver budgets derived from NED can grow only logarithmically in a
fixed-horizon limiting calculation. Their explicit derivation is the
next native-overlap note.

No endpoint coverage, common spatial contact projection, arbitrary-law
decoder transfer, or compatible large-horizon actual-law limit follows
solely from (MTP14). Those interfaces remain open. A separate audit
should check the uniform range-domination constant, the time-dependent
mass in (MTP7), and the limiting order in (MTP16)–(MTP17).
