# A direct Doob-law current without an entropy-clock exit

Date: 18 November 2026 UTC. Author: `/root`.
Identifier: **DQC31**, version 1.
Status: auxiliary exact current and conditional reduction; independent
audit requested. The signed coefficient-covariance comparison remains
unproved. The unrestricted target remains open.

DBC31 already constructs a genuine common probability with a bounded
likelihood and a small forward-entropy budget. Working directly under
that probability pays its generator perturbation by the same Brier
production used in CST/NCC, without returning to an old-law weighted
entropy through a compensator-clock stop. The favorable native `h`
drift is absorbed by this change of measure and is **not** retained as
an additional reserve in the resulting current.

The direct-law observation was identified independently by `/root` and
`/root/alternative`; `/root/native_current` checked its generator
interface and supplied the related native drift/bracket transfer now
recorded separately.

## 1. One already constructed probability and its literal receivers

Fix the classical index, sharp exponent and finite physical strip of
DBC31. The original probability is `P`, its common even row is `q`,
and `lambda/2<=q<=Lambda'=Lambda+lambda/2`. After deterministic
absorption of the small original source, the common shifted fold
`F>=0` is a supermartingale field until the true box exit `tau_j`.
Put

\[
 h=e^{-kF},\quad k=\theta/\alpha,\quad
 H_t=h(t\wedge\tau_j,Z_{t\wedge\tau_j})\in(0,1],
 \qquad H=H_0+M+A,\quad dA\ge0.
\]

DBC31 proves that `A` is continuous and

\[
 C_t=\int_0^t H_{s-}^{-1}dA_s,\qquad
 D_t={H_t\over m_0}e^{-C_t},\qquad
 m_0=E_P H_0\ge e^{-C_H\theta-o_j(1)}
 \tag{DQC1}
\]

is a positive bounded density martingale, `D_t<=1/m_0`. The probability
`dQ=D_H dP` includes the initial tilt `D_0=H_0/m_0`. Its forward jump
entropy obeys

\[
 K_Q:=E_Q\int_0^{H\wedge\tau_j}\!\int
       q(t,Z_{t-},w)\Psi(s(t,Z_{t-},w))\nu(dw)dt
 \le-\log m_0\le C_H\theta+o_j(1),
\]
\[
 s(t,z,w)={h(t,z+(0,w))\over h(t,z)},\qquad
 \Psi(s)=s\log s-s+1.
 \tag{DQC2}
\]

No claim is made that the new row `q s` is even or uniformly bounded
in the original structural class.

Before exit, the precise new generator on a smooth compact phase test
is

\[
 \mathcal A^Q\varphi
 =\mathcal A^P\varphi+
       \int q(s-1)[\varphi(z+(0,w))-\varphi(z)]\nu(dw).
 \tag{DQC3}
\]

Indeed `Delta D/D_-=s-1`, since `C` is continuous. The predictable
jump covariation with the original test martingale gives exactly the
second term in DQC3. In the conventional compensated generator this
is the row `q s` **together with** drift
`integral_(|w|<=1) w q(s-1) nu(dw)`. The uncompensated difference
form DQC3 is convenient below and does not drop that drift. At a
fixed classical stage on the live compact box, `s-1=O(|w|)` locally,
so its product with a smooth test increment is integrable at zero.
Finite annuli and localization give the general identity used below.

The entire density remains frozen at its **literal** true exit value.
From CFR/DBC, `h(tau_j,Z_tau_j)<=eta_(alpha,j)->0` at fixed alpha.
Thus

\[
 Q(\tau_j\le H)
 =E_P[D_{\tau_j}1_{\tau_j\le H}]
 \le\eta_{\alpha,j}/m_0\longrightarrow0.
 \tag{DQC4}
\]

There is no compensator-clock exit in this construction.

## 2. Unweighted color measures on Q and an exact semigroup observer

Let `mu_i,t^Q` be the live original-bit measures under `Q`, stopped
only at `tau_j`. They are not assigned the original row as their
generator. Use TKH29 v2's normalized tempered kinetic observer with
intensity

\[
 m_r(w)=a\exp(-|w|/r^{1/\sigma}),\qquad
 0<a<\lambda/2,\quad\ell=\lambda/2-a>0.
\]

For fixed terminal time `T_*`, let `r=T_*-t` and set

\[
 P_i(y)=\int G_r(y-\Xi_rz)\,d\mu_{i,t}^Q(z),\qquad
 \Xi_rz=(x+rv,v),\quad P=P_0+P_1,\quad u=P_1/P,
\]
\[
 E=\int{P_0P_1\over P}\,dy,\quad
 \beta_0=u^2,\quad\beta_1=(1-u)^2,\quad
 B_i(z)=\int G_r(y-\Xi_rz)\beta_i(y)dy.
 \tag{DQC5}
\]

These populations have no additional carried `h` weight. The observer
subtracts its exact deterministic generator, as in NCC6.

For the **reference even row** `q` in DQC3 define

\[
 A_i^w={G_r*(q(\cdot,w)\mu_i^Q)\over P_i}-m_r(w),\quad
 \mathsf A^w=(1-u)A_0^w+uA_1^w,\quad
 W^w=P u(1-u)(A_1^w-A_0^w).
 \tag{DQC6}
\]

They have the genuine algebraic floor `A_i>=ell`. The reference-row
part of the frozen Brier derivative is exactly

\[
 J_q=\iint\left\{\tfrac12(\mathsf A^wP+
                 (\mathsf A^w)'P')(\delta_wu)^2
                       +(\delta_wW^w)\delta_wu\right\}dy\nu(dw),
\]
\[
 \mathcal D_r=\iint P(\delta_wu)^2dy\nu(dw),\qquad
 \mathcal V_r=\iint{ |\delta_wW^w|^2\over
                   \mathsf A^wP+(\mathsf A^w)'P'}dy\nu(dw).
 \tag{DQC7}
\]

The prime is output translation by `D_rw=(rw,w)`. PBS gives
`J_q>=ell D_r/2-V_r`. Its output pairing is legal for this reference
even row; the asymmetric perturbation is kept separately.

## 3. Forward entropy pays the complete changed-generator perturbation

The remainder in DQC3 contributes exactly

\[
 \mathcal R_r=
 \sum_i\int d\mu_{i,t}^Q(z)\int
       q(s-1)[B_i(z+(0,w))-B_i(z)]\nu(dw).
 \tag{DQC8}
\]

This is a generator perturbation on the actual `Q` law, not a transfer
of a signed old-law integral. For `eta>=1`, `|x|<=1`, entropy duality
gives `(s-1)x>=-eta Psi(s)-e x^2/(2eta)`. Moreover, normalized
convolution and the two Brier derivatives give exactly as in CST,

\[
 \sum_i\int d\mu_i^Q\int q(\delta_wB_i)^2\nu(dw)
 \le4\Lambda'\mathcal D_r.
 \tag{DQC9}
\]

Put `eta_0=max(1,8e Lambda'/ell)`, and let `kappa_Q(t)` be the actual
entropy density from DQC2. Then

\[
 \mathcal R_r\ge-\eta_0\kappa_Q(t)-{\ell\over4}\mathcal D_r.
\]

The complete current therefore has both valid forms

\[
 \boxed{\quad dE\ge
       [J_q-\ell\mathcal D_r/4-\eta_0\kappa_Q(t)]dt
                          -dD_{\rm box}^Q,\quad}
 \tag{DQC10}
\]
\[
 \boxed{\quad dE\ge
       [\ell\mathcal D_r/4-\mathcal V_r
                            -\eta_0\kappa_Q(t)]dt
                          -dD_{\rm box}^Q.\quad}
 \tag{DQC11}
\]

The true finite-removal Brier secant costs no more than removed `Q`
mass. Hence DQC4 pays the entire box measure, including atoms and
diffuse exits. On a positive age floor all terms are first derived
on finite mark annuli. The bounded entropy gradients, TKH smoothness,
and the nonnegative entropy/square bounds justify the full-mark
passage. The actual drift in DQC3 was included in DQC8 throughout.

There is **no separate favorable `S_h` term** in DQC10--11. The
Feynman--Kac factor `exp(-C)` in the density has absorbed it. Adding
NCC's old-law `S_h` to this new-law current would count a term which
is absent from its generator calculation.

## 4. Coarse and fine faces on the same new law

The initial joint tagged law under `Q` has density `h_0/m_0` relative
to the original compact tagged entrance. Its L1 difference from that
entrance is at most `2(1-m_0)/m_0=O_H(theta)+o_j(1)`. Thus at a fixed
positive coarse age, positivity of the TKH kernel and the original
two compact tag masses give

\[
 E(0,T_*)\ge c_*>0
 \tag{DQC12}
\]

for sufficiently small fixed theta. Constants can be chosen uniformly
for theta in a small fixed interval.

For a deterministic time before exit, predictable/optional density
consistency gives the stronger phase-measure domination

\[
 \mu_{i,t}^Q(dz)\le m_0^{-1}h(t,z)\mu_{i,t}^P(dz).
 \tag{DQC13}
\]

The multiplier `exp(-C_t)` is at most one. Monotonicity and homogeneity
of Brier therefore imply

\[
 E_Q(t,r)\le m_0^{-1}E_{hP}(t,r).
 \tag{DQC14}
\]

The right side is exactly the bounded common-fold fine experiment
already checked in CFR/NTF/NCC, with its static native bad-source
removal. On `r_f=alpha^(sigma K)`, fixed `theta,K>0`, it satisfies

\[
 E_Q(T_*-r_f,r_f)\le {C\over m_0}
 [\alpha^{1-\eta}+e^{-c\alpha^{-K/2}}
                    +C_\theta\alpha^{\theta K/4+o(1)}]
 \longrightarrow0,
 \quad0<\eta<1.
 \tag{DQC15}
\]

As always, the classical/true-box limit is first taken at fixed alpha.
No raw exponential moment or asserted regularity of the new row enters
this domination argument.

Every nonnegative original path functional also transfers by
`E_Q Z<=m_0^(-1) E_P Z`. This pays the original curvature, absolute
transport, clipped-label error and path jump-bracket budgets. It does
not identify the actual `Q` drift with the original drift; the extra
term from DQC3 has its own entropy/bracket estimate.

## 5. Exact remaining sufficient comparisons

A sufficient exact signed gate is

\[
 \liminf_{j\to\infty}\int_0^{T_*-r_f}
       [J_{q,j}-\ell\mathcal D_{r,j}/4]dt
 \ge-o_\alpha(1)-\epsilon(\theta),\qquad
 \epsilon(\theta)\longrightarrow0.
 \tag{DQC16}
\]

The stronger, square-completed sufficient gate is

\[
 \limsup_{j\to\infty}\int_0^{T_*-r_f}
       [\mathcal V_{r,j}-\ell\mathcal D_{r,j}/4]dt
 \le o_\alpha(1)+\epsilon(\theta).
 \tag{DQC17}
\]

Either would contradict DQC12 after DQC2, DQC4 and DQC15, first
choosing theta small, then alpha small. **Neither gate is proved.**
The exact signed version retains cancellations that can be lost by
square completion. A rough `V<=CE/r` estimate restores the adverse
age clock and is not a proof of either displayed gate.

NCC19 remains a different sufficient comparison on the original
clock-stopped weighted law, with its retained native reserve. DQC16
has fewer receiving measures but a different actual prior and no
extra reserve. Their signed integrals must not be silently identified.

## Frozen inputs

- DBC31 v1, `root_bounded_common_doob_law_and_forward_entropy.md`,
  `c0d1bd246570511502885160fdc1ba1c81bde8e1`.
- CST31 v1, `root_compensator_clock_forward_entropy_and_brier_cross.md`,
  `02a316b5455e4e38abe9f8c04ddf16d2391d81fd`; its sender-square algebra
  is used, but its clock transfer is unnecessary on Q.
- NCC31 v1, `native_tempered_brier_cross_entropy_current.md`,
  `fe1416b5a55596e687969b27c7a6159c5e568210`.
- TKH29 v2, `research/2026-11-18-morning-continuation/notes/native_tempered_kinetic_horizon.md`,
  `5ed5d24c8d0f77d25510feb963c16cd8cf63296e`.
- PBS29 v1, same morning folder,
  `native_positive_brier_square_and_prior_heat.md`,
  `208b71a3c871059dfeadddb36c26dec525af736c`.
- NTF31 v1, `native_stable_observation_fine_face_and_clock_limit.md`,
  `a1c2e8e5d8908d5d925dcc3d518297cc7b6c9b6e`.
