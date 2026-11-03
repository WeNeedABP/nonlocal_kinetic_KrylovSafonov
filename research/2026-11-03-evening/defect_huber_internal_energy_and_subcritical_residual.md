# Huber stopping pays the original coarse response; a sharper reduction for sigma below one

Date: 2026-11-03. Authors: `/root` (Huber and cutoff proposal),
`/root/defect` (actual-source reconstruction and complete derivation).
Status: exact auxiliary theorem and normalized sharp-family reduction;
independent audit requested. The coarse additive-continuation error
remains unproved.

This note uses the STRONGER data actually supplied by MRP, not merely
an arbitrary `L2` fidelity hypothesis: the globally clipped color is
nonnegative, its initial mean wrong-color mass is `O(alpha)`, and its
continuous finite-variation source has expected variation `O(alpha)`.
The original unclipped profile need not be nonnegative.

## HIE1. Exact inherited input and its source

The complete MRP source was read:
`../../sharp_profile_relaxed_martingale_realization_20261027a.md`,
Git blob `24bf43568433987c8b6f000bae1ca60d227d8b25`, especially
MRP1.3--1.5 and MRP5--7.

For the true profile martingale `M=U(t,X_t,V_t)`, MRP's initial
two-anchor hypothesis is `E|M_0-I|<=D alpha`. Its global near-range
and actual stable moment bounds give
`E dist(M_t,[0,1])<=C alpha`. Clip AFTER realizing the original law:

\[
 c(t,z)=\operatorname{clip}_{[0,1]}U(t,z),\qquad
 c(t,Z_t)=c(0,Z_0)+N_t+B_t.                            \tag{HIE1}
\]

MRP6 obtains this by writing
`clip M=M+M^--(M-1)^+` and taking the two convex Doob--Meyer
decompositions. Their compensators have continuous paths: the
physical jump compensator has a `dt` density, and the continuous
martingale local-time terms are continuous. Thus `B` is continuous
predictable finite variation, with

\[
             E\operatorname{TV}(B)\le C\alpha.       \tag{HIE2}
\]

The clipped color is bounded between zero and one and retains the
EXACT same-time kinetic-alpha modulus. Its actual jumps are the
literal clipped receiving increments. The retained initial label
and clipping give `E|c(0,Z_0)-I|<=D alpha`.
Conditioning the balanced mixture on either immutable initial color
only changes these constants by the reciprocal of its fixed mass.

For the lower branch use `C=c`; for the upper use `C=1-c`.
Each is a nonnegative bounded actual semimartingale

\[
 C_t=C_0+N_t+A_t,\quad 0\le C_t\le1,\quad
 m=EC_0,\quad S=E\operatorname{TV}(A),\quad
                         m+S\le C\alpha.             \tag{HIE3}
\]

The source `A` is continuous. Its sign is unrestricted. The result
below applies whenever these exact data are supplied; they are
established MRP consequences, not extra target assumptions.

## HIE2. Stop at the actual wrong-color level

For `0<epsilon<1`, define

\[
 \tau=T\wedge\inf\{t\ge0:C_t\ge\epsilon\},           \tag{HIE4}
\]

including a possible initial exit. Optional stopping for the true
martingale part gives

\[
 EC_\tau\le m+S,\qquad
                  P(\tau<T)\le{m+S\over\epsilon}.   \tag{HIE5}
\]

The endpoint is the TRUE POSTvalue at a jump exit. A continuous
crossing has `C_tau=epsilon`. Neither kind of exit is discarded.
The same estimate holds with the event of an actual level hit at
the nominal terminal time included when needed.

## HIE3. Internal receiving energy gains a factor epsilon

Use the convex `C1` Huber function on `[0,infinity)`

\[
 Q_\epsilon(r)=
 \begin{cases}r^2,&0\le r\le\epsilon,\\
        2\epsilon r-\epsilon^2,&r\ge\epsilon.
 \end{cases}
\]

It satisfies `0<=Q_epsilon(r)<=2epsilon r` and
`0<=Q'_epsilon<=2epsilon`. Its convex semimartingale formula,
stopped at the genuine `tau`, has nonnegative continuous-bracket
and jump-remainder terms. For a jump whose source and receiver
both lie in `[0,epsilon]`, the jump remainder is exactly
`(Delta C)^2`. Therefore

\[
\begin{split}
 E\sum_{0<t\le\tau,\ C_t\le\epsilon}(\Delta C_t)^2
 &\le E Q_\epsilon(C_\tau)-E Q_\epsilon(C_0)
                    -E\int_0^\tau Q'_\epsilon(C_{t-})dA_t\\
 &\le2\epsilon m+4\epsilon S.                       \tag{HIE6}
\end{split}
\]

For rigor one may smooth the convex `C1` function, localize the
martingale, and pass by Fatou to the nonnegative correction terms;
the uniformly bounded derivative controls the signed source.
The continuous martingale bracket is KEPT as a nonnegative term,
not incorrectly asserted absent for a merely continuous profile.

With the actual physical jump compensator, HIE6 is exactly

\[
 E\int_0^\tau\!\int_{C(t,X_t,V_{t-}+w)\le\epsilon}
       |\Delta_w C|^2 k_t(w)\nu(dw)dt
                    \le2\epsilon m+4\epsilon S.     \tag{HIE7}
\]

The pre-source is alive, hence is at most epsilon. A jump landing
exactly at epsilon is included in this internal term. Every
physical receiving value is the original one.

## HIE4. True jump-exit receiving values have a linear budget

A physical jump from an alive source to a receiver with `C'>epsilon`
is the unique first exit jump. The Levy-system identity gives

\[
 E\int_0^\tau\!\int_{C'>\epsilon}C'k_t(w)\nu(dw)dt
   =E[C_\tau 1_{\{\tau>0,\ \tau\text{ is a physical jump},
                                  \ C_\tau>\epsilon\}}]
   \le m+S.                                         \tag{HIE8}
\]

In particular the source value has not been substituted for the
receiver overshoot. The pre-alive indicator includes that actual
exit jump in the compensated formula. An initial exit has no
physical jump contribution. A continuous exit is paid in HIE5,
not in HIE8. A continuous finite-variation source contributes no
extra jump product; sources with jumps need their additional
true POST ledger and are outside the present input.

## HIE5. The coarse original-color generator response

Use MAD's age bands
`h_j=T2^(-(j+1))`, `I_j=[T-2h_j,T-h_j]`, `0<=j<J`.
Let `0<rho<=1` and `r_j=rho h_j^(1/sigma)`.
For any admissible even additive reference `a`, define the original
coarse response before the genuine stop by

\[
 \mathcal C_C=E\sum_{j<J}\int_{I_j\cap[0,\tau]}
                  \int_{|w|\ge r_j}(k-a)\Delta_w C\,d\nu dt.
                                                               \tag{HIE9}
\]

Evenness makes this equal to the half-second-difference response
on the same symmetric mark sets. Split its literal receiving
integral into `C'<=epsilon` and `C'>epsilon` AFTER this equality.
For the first part apply Cauchy--Schwarz and HIE7. Its coefficient
square measure is at most

    sum_(j<J) |I_j| integral_(|w|>=r_j) (k-a)^2/k dnu
                       <=C J rho^(-sigma).

For the second part, `|Delta C|=C'-C<=C'`, and fixed ellipticity
converts `|k-a|` to a constant multiple of `k`. HIE8 pays it.
Consequently

\[
 \boxed{\quad
 |\mathcal C_C|\le C\rho^{-\sigma/2}
                   \sqrt{J\epsilon(m+S)}+C(m+S).
 \quad}                                             \tag{HIE10}
\]

In fact the proof bounds the integral of the absolute first-increment
response after the internal/exit split, so it does not depend on an
unrecorded signed cancellation. For the common color `c`, the upper
branch has `Delta c=-Delta C`; the same bound applies.

At `J=O(1/alpha)`, `m+S=O(alpha)` and a fixed rho, HIE10 is
`O(sqrt(epsilon)+alpha)`. Simultaneously HIE5 gives exit probability
`O(alpha/epsilon)`. For instance epsilon=sqrt(alpha) makes both
errors tend to zero. Thus the previously displayed critical
`sqrt(J alpha)` bound is not the strongest estimate for the actual
MRP family. Its stronger near-binary `L1` and continuous-source
data are essential here.

## HIE6. For sigma below one, both coarse color and fine test terms vanish

Let `f=c(T,.)`, and let `u=P^a_(.,T)f` be the same isotropic
additive backward test for both branches. The exact clipped color
has the global alpha modulus, so PSC2--3 prove its terminal
admissibility and the SIGNED terminal-tail bound
`C delta^(alpha/sigma)`. Those arguments use only the terminal
modulus and boundedness, and therefore also apply to the Lipschitz
clipping function, without requiring a classical derivative of c.

Choose a fixed structural `L>0` and

\[
 J_\alpha=\left\lceil{L\over\alpha\log2}\right\rceil,
 \quad\delta_\alpha=T2^{-J_\alpha}.
\]

Stop each original branch at its own true level exit HIE4 and
retain only times at most `T-delta_alpha`. Define the exact
COARSE continuation-error response

\[
 \mathcal R_i=
 E_i\sum_{j<J_\alpha}\int_{I_j\cap[0,\tau_i]}
    \int_{|w|\ge r_j}(k_i-a)
           \Delta_w[u-c](t,Z_{t-})\,\nu(dw)dt,
 \qquad r_j=\rho_\alpha h_j^{1/\sigma}.              \tag{HIE11}
\]

The full defect `d_i(f)` splits exactly into HIE11, the coarse
original-c response HIE9, the fine additive-u response, and the
signed remaining future after the retained time/exit face. The
last face is at most
`P_i(tau_i<T)+C delta_alpha^(alpha/sigma)` by the bounded original
Dynkin formula and PSC7. The fine additive-test response is at most

\[
 C J_\alpha\rho_\alpha^{2-\sigma},                  \tag{HIE12}
\]

by MAD8 on the actual full row. All terms have their original
common physical clock and actual receiving states.

For `0<sigma<1`, set

\[
 \beta={2\over3-\sigma},\qquad
 \theta={1-\sigma\over3-\sigma}>0,\qquad
 \epsilon_\alpha=\rho_\alpha=\alpha^\beta.           \tag{HIE13}
\]

Then the true exit cost, internal coarse cost, and fine test cost
have, respectively, the powers

\[
 \alpha/\epsilon_\alpha=\alpha^\theta,
\quad \rho_\alpha^{-\sigma/2}\sqrt{\epsilon_\alpha}
                                      =\alpha^\theta,
\quad \alpha^{-1}\rho_\alpha^{2-\sigma}
                                      =\alpha^\theta.
\]

With `L` fixed, HIE5, HIE10--12 therefore prove

\[
 \boxed{\quad
 |d_i(f)-\mathcal R_i|
        \le C_L\alpha^\theta+C e^{-L/\sigma}.
 \quad}                                             \tag{HIE14}
\]

The fixed factor `T^(alpha/sigma)` in the terminal tail is absorbed
in the structural constant. If the two additive endpoint laws have
common-component mass `m`, their original terminal color errors are
at most `m_i+S_i=O(alpha)`. Hence

\[
       m\le\mathcal R_1-\mathcal R_0
                     +C_L\alpha^\theta+C e^{-L/\sigma}.\tag{HIE15}
\]

Choose `L` once to make the final term less than `m/4` and then
let alpha decrease. The normalized opposite-anchor family forces
`mathcal R_1-mathcal R_0>=m/2` for small alpha. Proving that this
SAME coarse continuation-error contrast tends to zero would finish
the communication contradiction in this order range. No such
bound is claimed here.

## HIE7. Exact boundary of the cutoff argument

More generally take epsilon=`alpha^p`, rho=`alpha^q`. Vanishing
exit, coarse and fine costs require

    p<1,              p>q sigma,             q(2-sigma)>1.

These strict inequalities are simultaneously feasible exactly when
`sigma<1`. This is a limitation of the stated cutoff estimates,
not a refutation of a different estimate for `sigma>=1`.
At a fixed mark factor rho, the Huber coarse improvement itself is
valid for EVERY `0<sigma<2`.

The remaining HIE11 term contains the additive backward continuation
minus the original clipped color, evaluated at the actual receiving
phases. Neither a small original bracket, a small original exit
probability, nor the corresponding reference law's density identifies
that future-dependent field with the clipped color. No original
future or POSTexit face has been changed. A new signed estimate or
an actual occupation comparison is still required.

Sources: complete MRP version cited in HIE1; MAD and PSC in this
window for the exact marked decomposition and continuous terminal
test interface. HIE2--15 are proved explicitly above.
