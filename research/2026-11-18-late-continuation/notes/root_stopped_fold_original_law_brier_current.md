# An original-law Brier current with a logarithmic folded stop

Date: 18 November 2026 UTC. Author: `/root`.
Identifier: **SFC31**, version 2.
Status: auxiliary stopped-law reduction and fine-face theorem;
independent audit requested. The signed current comparison below is
unproved. The unrestricted target remains open.

The source-absorbed folded barrier is itself a nonnegative
supermartingale. Its maximal inequality gives a much stronger live
near-bit restriction than a maximal second-moment estimate for the
clipped field alone. A logarithmic threshold costs a vanishing genuine
receiving mass and permits an arbitrarily small polynomial observation
floor. On this stopped experiment the exact tempered current can be
used directly under the original common even law: no change of
probability or entropy-clock receiver is needed.

The first exponential-cap stopping observation was independently
developed by `/root/native_current`. The unscaled folded stopping,
polynomial separation, and original-law current below were derived by
`/root` while checking that observation.

## 1. One nonnegative supermartingale and its true stopping loss

Use CPB v2 and the same common phase law P as CFR31. Let I be its
immutable original bit. Use DBC31's source-absorbed barrier

\[
 F_j(t,z)=\min(W_j(t,z),1-W_j(t,z))+B_j(t,z)+E_j(t),
 \qquad E_j(t)=\int_t^H e_j(s)ds.
 \tag{SFC1}
\]

Here B_j is the amplified DFB barrier, B_j>=0, E_j>=0, and all
classical fields, original tails, approximation boxes and fixed
structural constants are unchanged. The exact inherited inequalities
are

\[
 F_j\ge0\quad\hbox{globally},\qquad
 (T+L_{q_j})F_j\le0\quad\hbox{before the true box exit }\tau_j,
 \qquad E_P F_j(0,Z_0)\le C_H\alpha+o_j(1).
 \tag{SFC2}
\]

The row q_j is the common CPB even selector, with
`lambda/2<=q_j<=Lambda'=Lambda+lambda/2`. The favorable native
curvature in SFC2 is retained, although the unweighted current below
does not contain that reserve as a separate term.

Keep F_j frozen after tau_j at its literal nonnegative receiving
value. It is a nonnegative supermartingale. This follows either from
the localized CPB/DFB formula and Fatou, or from the finite-stage
integrable power range barrier and the same localized formula. The
actual receiving value is not replaced by a threshold. In particular,
for L>1 define

\[
 \zeta_L=\inf\{t\in[0,H]:
       F_j(t\wedge\tau_j,Z_{t\wedge\tau_j})\ge\alpha L\}.
\]

The usual initial-time convention is used if the threshold already
fails. Bounded optional sampling and nonnegativity give

\[
 P(\zeta_L\le H)
       \le {C_H\over L}+{o_j(1)\over\alpha L}.
 \tag{SFC3}
\]

For an unbounded stopping receiver one first localizes, uses its full
nonnegative value in the inequality, and passes by Fatou. This is the
nonnegative-supermartingale maximal inequality, not an estimate of the
raw label's absolute maximal fluctuation.

We must also preserve the original branch. Put f_j=clip_[0,1] W_j and

\[
 \gamma_j=\inf\{t\in[0,H]:
    |f_j(t\wedge\tau_j,Z_{t\wedge\tau_j})-I|\ge1/2\},
 \qquad \rho_j=\tau_j\wedge\zeta_L\wedge\gamma_j.
 \tag{SFC4}
\]

NDT31's original-law maximal clipped estimate gives

\[
 P(\gamma_j\le H)\le C_H\alpha+o_j(1).
 \tag{SFC5}
\]

In particular, a jump from near zero to near one is stopped even
though the common fold can be small at both endpoints. No sender-only
identity for the own-color generator is used. The original true-box
probability is o_j(1) at fixed alpha, by CPB/AHB. Consequently the one
combined receiving measure at rho_j, counting simultaneous exits once,
has total probability mass

\[
 \delta_{\alpha,j,L}
 \le {C_H\over L}+C_H\alpha+o_{j,\alpha,L}(1).
 \tag{SFC6}
\]

All limiting assertions below first take j to infinity at fixed alpha
and L. There is no uniformity claim in a diverging L before that
classical passage. At sufficiently large j, DFB's global growth also
makes the folded threshold fail at every true box receiver; retaining
the separate harmless box term in SFC6 avoids needing that simplification.

## 2. A genuine live band and quantitative separation

Let mu_i,t be the original P color measures live strictly before rho_j.
On an I=0 live sender, the branch condition gives W_j<1/2, so the fold
equals W_j. Since B_j+E_j>=0 and F_j<alpha L,

\[
 W_j(t,z)\le\alpha L\quad(I=0),\qquad
 W_j(t,z)\ge1-\alpha L\quad(I=1).
 \tag{SFC7}
\]

The second inequality follows on the other branch. Negative overshoots
of color zero or positive overshoots of color one only strengthen these
one-sided bounds. In particular

\[
 |f_j(t,z)-i|\le\alpha L
           \quad\hbox{at every live source of color }i.
 \tag{SFC8}
\]

We do not need to assert a two-sided raw-error band on the entire
unbounded phase box.

Use the inherited sharp same-time kinetic distance d and its exact
normalization: on the approximation boxes,

\[
 |W_j(t,z')-W_j(t,z)|
       \le(1+C_s\alpha)d(z,z')^\alpha+2\delta_j,
 \qquad \delta_j\longrightarrow0\ (j\to\infty).
 \tag{SFC9}
\]

Fixed changes among the inherited equivalent kinetic gauges only add
a fixed constant to C_s. For an opposite live pair SFC7 gives

\[
 d(z,z')\ge
 \left({1-2\alpha L-2\delta_j\over1+C_s\alpha}\right)^{1/\alpha}
 \quad\hbox{when the numerator is positive}.
 \tag{SFC10}
\]

After the fixed-alpha classical passage, for alpha L<=1/8 this is at
least

\[
                   \varrho_{\alpha,L}=e^{-4L-C_s}.
 \tag{SFC11}
\]

For finite sufficiently large j one can replace this by half its value.
Indeed `log(1-2 alpha L)>=-4 alpha L` and
`log(1+C_s alpha)<=C_s alpha`. The one-sided raw bounds therefore give
separation even though only clipped two-sided fidelity was asserted.

## 3. An arbitrarily slow polynomial fine floor

Take TKH29 v2's exact tempered probability observer. In the future
chart Xi_r(x,v)=(x+rv,v), write

\[
 P_i(t,r,y)=\int G_r(y-\Xi_rz)d\mu_{i,t}(z),\qquad
 E(t,r)=\int {P_0P_1\over P_0+P_1}dy.
 \tag{SFC12}
\]

There is no carried h factor in these populations. The standardized
observer K has an exponential norm moment, so
`P_K(|U|>R)<=C exp(-c_0 R)` for R>=1. The central-noise geometry used
in NTF31 is unchanged: if two opposite sources can both produce the
same output using standardized noises of size at most R, then

\[
                         d(z,z')\le C r^{1/\sigma}R.
 \tag{SFC13}
\]

Whenever this upper bound is smaller than half SFC11, the two central
output populations have disjoint supports. Their Brier risk is exactly
zero. Removing the observer tails costs their total mass because the
two Brier derivatives lie in [0,1]. Thus

\[
 E(t,r)\le C e^{-c_0 R}
 \quad\hbox{if}\quad
 C r^{1/\sigma}R<\tfrac12 e^{-4L-C_s},
 \tag{SFC14}
\]

after the fixed-alpha classical passage. This is a static output-tail
deletion for an upper bound, not a new physical stopping rule.

Now fix **any** K_*>0. Put

\[
 \ell_\alpha=\log(1/\alpha),\qquad
 L={K_*\over16}\ell_\alpha,\qquad
 r_f=\alpha^{\sigma K_*},\qquad R=\alpha^{-K_*/2}.
 \tag{SFC15}
\]

For sufficiently small alpha, L>1 and alpha L<=1/8. The ratio of the
left side of SFC14's condition to its right side is bounded by a
constant times alpha^(K_*/4), so the condition holds. Therefore

\[
 \boxed{\quad
 E(T-r_f,r_f)\le C\exp[-c_0\alpha^{-K_*/2}]+o_j(1),
 \qquad
 \delta_{\alpha,j,L}\le {C_{H,K_*}\over\ell_\alpha}
                         +C_H\alpha+o_{j,\alpha}(1).
 \quad}
 \tag{SFC16}
\]

The fine face decays faster than every fixed power of r_f, while
K_* may be as small as a subsequent *unweighted* error estimate
requires. The receiving bound is only logarithmic. It must not be
multiplied by a singular age weight and then called paid: such a
weighted current requires its own receiving estimate.

At a fixed coarse age T in a compact positive interval, the compact
original tagged entrance and strict positivity of G_T give
`E(0,T)>=c_*>0`, uniformly for small alpha and large j. Initial
threshold/branch removals cost at most SFC6, so this lower bound
survives. All constants in this coarse claim are independent of alpha
and L once their removed mass is sufficiently small.

## 4. The exact original-law current and the remaining signed gate

For the same live measures and horizon r=T-t, use the exact TKH shape
generator with coefficient

\[
 m_r(w)=a e^{-|w|/r^{1/\sigma}},\qquad
 0<a<\lambda/2,\qquad \ell=\lambda/2-a>0.
\]

Define the genuine observed reference coefficients and posterior

\[
 A_i^w={G_r*(q_j(\cdot,w)\mu_i)\over P_i}-m_r(w),\quad
 P=P_0+P_1,\quad u=P_1/P,\quad
 \mathsf A^w=(1-u)A_0^w+uA_1^w,
\]
\[
 \mathscr W^w=P u(1-u)(A_1^w-A_0^w),\qquad
 \mathcal D_r=\iint P(\delta_wu)^2dy\,\nu(dw).
 \tag{SFC17}
\]

The exact full-mark reference current is

\[
 J_{q_j}(t,r)=\iint\left\{
 {\mathsf A^wP+(\mathsf A^w)'P'\over2}(\delta_wu)^2
                +(\delta_w\mathscr W^w)(\delta_wu)\right\}
                                  dy\,\nu(dw).
 \tag{SFC18}
\]

Primes denote output translation by D_rw=(rw,w). PBS29's pairing is
legitimate for the even original row. Each A_i>=ell, so the first
term integrates to at least ell D_r. The common phase row does not
make its two conditional averages equal.

The original stopped population equation, the exact observer shape
identity, and the Brier chain rule give

\[
 \boxed{\qquad
 dE(t,T-t)=J_{q_j}(t,T-t)dt-d\mathcal R_{\rm rec}^T(t),
 \qquad 0\le d\mathcal R_{\rm rec}^T\le dD_{\rm rec}(t).
 \qquad}
 \tag{SFC19}
\]

At a jump or an atom of deletion the genuine finite Brier secant is
used. At continuous receiving times its gradient has the same bound.
The whole actual box/fold/branch receiver is convolved at its receiving
state and counted once. The same mark may appear in the pre-removal
generator and that receiving measure; deleting it from both would be
an incorrect killed generator. Finite symmetric mark annuli and
positive age floors justify pairing first; TKH's higher relative
derivative bounds and bounded entropy gradients justify their removal.

There is no Doob perturbation, no entropy expenditure, and no extra
native h reserve in SFC19. In particular it retains the full positive
reference square before any estimate of the signed covariance.

A sufficient exact remaining condition is

\[
 \boxed{\quad
 \liminf_{j\to\infty}
 \int_{T_1}^{T_2}\int_0^{T-r_f}
                J_{q_j}(t,T-t)\,dt\,dT\ge-o_\alpha(1).
 \quad}
 \tag{SFC20}
\]

Here all horizons use the same actual stop rho_j and the same original
law. Integrating SFC19, using its coarse positive face, SFC16, and the
unweighted receiving mass bound would give a contradiction. Condition
SFC20 has **not** been proved. Bounding the covariance by its square
completion still produces a potentially unpaid `E/r` clock.

## 5. Moving-test errors on the stopped experiment

SFC8 improves the deterministic calibration needed in NPT31: use the
bounded clipped field f_j and the band g=alpha L. Pairing the signed
current before taking absolute values gives

\[
 |\mathcal X_r-\mathcal X_r^{f_j}|
                         \le C\alpha L/r.
 \tag{SFC21}
\]

This is NPT's conditional-covariance identity with I replaced by f_j;
it uses no generator identity for clipping. The original-law
populations now have complete L1 time variation at most
`C log(T/r_f)+D_rec`, by even pairing and the L1 kernel derivative
bound. Therefore replacing I by f_j in a moving-posterior time test
costs at most

\[
 C\alpha L[\log(T/r_f)+D_{\rm rec}]
                           =O_{H,K_*}(\alpha\ell_\alpha^2).
 \tag{SFC22}
\]

These are observer and moving-test estimates. A subsequent stochastic
product involving f_j must use CPB's smooth-clipping/Tanaka passage
on the actual source law, retaining its separately paid convex jump
remainders. A Lebesgue-almost-everywhere material chain rule alone
would not justify its use under a possibly singular occupation.
As in NPT, the main posterior time derivative is the Brier
energy itself. SFC21--22 pay calibration errors; they do not prove
the sign in SFC20.

## Frozen inputs

- CPB v2, `research/2026-11-09-signed-current/notes/classical_prelimit_common_folded_transport_bridge.md`,
  `9c264371414cff9e6206dfe9c9abb6c36147c00d`.
- DFB28 v2, `research/2026-11-17-evening-continuation/notes/material_deterministic_fold_range_barrier.md`,
  `9c1127952e835436345db351fdbb8f8df5760c76`.
- CFR31, `root_common_fold_bounded_exponential_current.md`,
  `f90baeb3bc9fbc4d07eb387a0014198c73a03b51`.
- DBC31, `root_bounded_common_doob_law_and_forward_entropy.md`,
  `c0d1bd246570511502885160fdc1ba1c81bde8e1`.
- NDT31, `native_doob_clipped_drift_and_bracket_transfer.md`,
  `d1c353c52cdd3d31b3d178b70bc654b97038c5ce`.
- NPT31, `native_posterior_covariance_and_material_test_control.md`,
  `63dad1856cec0e5bc8ef8281d73c9754c26355cf`.
- TKH29 v2, `research/2026-11-18-morning-continuation/notes/native_tempered_kinetic_horizon.md`,
  `5ed5d24c8d0f77d25510feb963c16cd8cf63296e`.
- PBS29 v1, `research/2026-11-18-morning-continuation/notes/native_positive_brier_square_and_prior_heat.md`,
  `208b71a3c871059dfeadddb36c26dec525af736c`.
- NTF31, `native_stable_observation_fine_face_and_clock_limit.md`,
  `a1c2e8e5d8908d5d925dcc3d518297cc7b6c9b6e`.

All listed source statements were read in full during this window;
their existing audit scopes are retained in the current source index.

Version 1, blob `24bd3f7d59611b6ee95cb570e597268a128a5a6a`, is retained
at `../versions/root_stopped_fold_original_law_brier_current_v1.md`.
Version 2 clarifies the actual-source clipping convention in Section 5
following `/root/alternative`'s review. The stopped-current theorem,
fine schedule and observer calibration estimates are unchanged.
