# A nonuniform common density defeats a signed finite-refinement bound

Date: 2026-11-10 UTC. Author: /root/transport_alternative.
Abbreviation: **SFR**, version 2. Status: frozen-prior diagnostic; independent
audit requested. No fixed-horizon native counterexample is claimed.

Version 1, dde1a17c0fbe7fcbe4cc45c12f6ccfe4045837e1, is preserved as
versions/nonuniform_density_signed_current_refinement_obstruction_v1.md.
Version 2 adds Section 7: the same obstruction on the real line with
one fixed compactly supported prior. The circle formulas are unchanged.

PFR's positive-current obstruction had a flat output density and a
complete first-order signed cancellation. The construction below removes
that flatness. It gives a strictly positive first-order COMPLETE signed
current while every fixed finite copy-refinement risk drop is second
order. It can be stated for the exact frozen natural-Doob/TBC scalar
current, including all velocity marks and the reference-copy subtraction.

## 1. Frozen natural row and actual scalar copy convention

Take d=1, 0<sigma<2, m=1+sigma, nu(dw)=|w|^(-1-sigma)dw, and
ell(w)=<w>^(-m). Choose fixed 0<q_0<q_1 and
0<A_0<q_0 2^(-m/2). All parameters are fixed throughout.

The physical velocity at the frozen prior is V=0. Position X is
on the circle T=R/(2pi Z). A common original increment-even row
will be defined below as q(X,w)=q_0+(q_1-q_0)I(X). At this frozen
velocity the natural Doob row is exactly

\[
Q(X,0,w)=q(X,w)\ell(w).
\tag{SFR1}
\]

Thus its full even reference floor A_0 ell(w) is legal. The TBC scalar
observation, taken modulo the circle, is

\[
O_\tau=X+\tau V+W_\tau=X+W_\tau,\qquad
W_\tau=\int_0^\tau r\,dS_r,
\]

where S has the symmetric tempered Levy measure A_0 ell(w)nu(dw).
Let k_tau be the wrapped density of W_tau. It is smooth and positive
for fixed tau>0. Its Fourier multipliers are

\[
a_n(\tau)=
 \exp\!\left[-A_0\int_0^\tau dr\int_{\mathbb R}
                  (1-\cos(nrw))\ell(w)\nu(dw)\right]>0.
\tag{SFR2}
\]

In particular the first two multipliers are positive. For
0<tau_f<tau, the increment int_(tau_f)^tau r dS_r is independent
of W_(tau_f), so k_tau is an additional convolution of k_(tau_f).
This is the comparison used below; no semigroup in tau is asserted.

Fix tau>0 and any finite refinement ratio C>1; put tau_f=tau/C.
A velocity jump w changes the scalar output by tau w. Every receiving
difference in the current below uses this map.

## 2. Prescribe the coarse density and posterior by finite Fourier modes

Fix 0<b<1/2 and give X the strictly positive common density

\[
\rho(x)=1+b\cos x
\]

relative to normalized Haar measure dx/(2pi). The observed total density
is

\[
P_\tau(x)=\rho*k_\tau(x)=1+B\cos x,\qquad B=b\,a_1(\tau)>0.
\tag{SFR3}
\]

Define the smooth fixed function

\[
\psi(x)
=-{1\over a_1(\tau)}\cos x-{B\over2}
          -{B\over2a_2(\tau)}\cos 2x,
\qquad
f(x)={\psi(x)\over\rho(x)}.
\tag{SFR4}
\]

Then psi*k_tau=-P_tau cos x exactly. For sufficiently small
epsilon>0 the duty cycle

\[
p_\epsilon(x)=\tfrac12+\epsilon f(x)
\]

lies in [1/4,3/4]. It is not itself the tag. Use PFR's explicit
cell construction: in each of N equal cells J_k beginning at x_k,
let the actual binary tag I_(epsilon,N) be one on the initial
fraction p_epsilon(x_k) of that cell and zero elsewhere.

For each fixed smooth test phi, the cellwise estimate gives

\[
\left|\int \rho(I_{\epsilon,N}-p_\epsilon)\phi\right|
\le C_{\rho,f}N^{-1}\|\phi\|_{C^1}.
\tag{SFR5}
\]

Apply this to translated derivatives of k_tau and k_(tau_f).
Because their total densities are bounded below, choosing N after
epsilon sufficiently large gives, at both ages,

\[
\left\|u_t-\left(\tfrac12+\epsilon g_t\right)\right\|_{C^2}
\le\epsilon^3,\qquad
g_t={\psi*k_t\over \rho*k_t},
\quad t\in\{\tau,\tau_f\}.
\tag{SFR6}
\]

Here u_t is the true posterior of the actual binary striped tag.
In particular g_tau=-cos x, so the coarse posterior is
u_*=1/2-epsilon cos x up to the stated C2 error. It stays uniformly
away from zero and one.

## 3. Exact common coefficient and complete current

Set Delta=q_1-q_0>0, qbar=(q_0+q_1)/2, and use the common row

\[
q_{\epsilon,N}(x,v,w)=q_0+\Delta I_{\epsilon,N}(x).
\tag{SFR7}
\]

It is independent of v and w, and is increment-even. Since the tag
is a deterministic function of the same latent X, its two conditional
original rates at the frozen observation are q_0 and q_1 exactly.
The transformed conditional rates are q_i ell(w).

At u=u_tau, put U=u(1-u), a=q_0(1-u)+q_1u, and

\[
d_w=\tfrac12[u(x+\tau w)+u(x-\tau w)-2u(x)],\quad
E_w=\tfrac12\sum_\pm[u(x\pm\tau w)-u(x)]^2.
\]

The entire paired TBC/DOP scalar current is

\[
{\cal J}_\epsilon
=\int_{\mathbb T}P_\tau(x)\int_{\mathbb R}\ell(w)
 \{2\Delta U(x)d_w-[a(x)-A_0]E_w\}\nu(dw)\,dx.
\tag{SFR8}
\]

The reference subtraction has its exact sign and size. The negative
physical square is retained. No mark tail or channel is removed.

For the exact coarse low mode u_*(x)=1/2-epsilon cos x, write
z=cos(tau w). Direct integration of the first four cosine moments
under P_tau=1+B cos x yields

\[
\begin{split}
\int_{\mathbb T}P_\tau
 \{2\Delta U_*d_{*,w}-(a_*-A_0)E_{*,w}\}\,dx
={}&{\Delta B\epsilon\over4}(1-z)\\
&-(qbar-A_0)\epsilon^2(1-z)
 -{\Delta B\epsilon^3\over4}(1-z^2).
\end{split}
\tag{SFR9}
\]

For verification, E_*=epsilon^2[
cos^2x(1-z)^2+sin^2x sin^2(tau w)].
The covariance integral contributes
(Delta B epsilon/4)(1-z)
 -(3Delta B epsilon^3/4)(1-z).
The remaining cubic term from the negative square combines with
it to give -(Delta B epsilon^3/4)sin^2(tau w).

Define the strictly positive finite tempered symbols

\[
\kappa(r)=\int_{\mathbb R}(1-\cos(rw))\ell(w)\nu(dw),
\qquad r>0.
\]

Equation SFR9 gives the exact limiting formula

\[
{\cal J}_{*,\epsilon}
={\Delta B\over4}\kappa(\tau)\epsilon
 -(qbar-A_0)\kappa(\tau)\epsilon^2
 -{\Delta B\over8}\kappa(2\tau)\epsilon^3.
\tag{SFR10}
\]

The C2 error in SFR6 changes the full integrand by at most
C epsilon^3 min(|w|^2,1) at the fixed tau. This is integrable against
ell nu. Hence

\[
{\cal J}_\epsilon
={\Delta B\over4}\kappa(\tau)\epsilon+O(\epsilon^2)
\ge c_\tau\epsilon>0
\tag{SFR11}
\]

for small epsilon. This is the complete signed current, not its
positive part.

## 4. Every fixed finite copy refinement changes risk only quadratically

Let R_t=int P_t u_t(1-u_t). From SFR6,

\[
R_t=\tfrac14-\epsilon^2\int P_t g_t^2+O(\epsilon^4),
\qquad t\in\{\tau,\tau_f\}.
\tag{SFR12}
\]

The normalization int P_t=1 is exact. The tag prior need not be fair;
the expression u(1-u)=1/4-(u-1/2)^2 is exact regardless of that prior.

The additional convolution from tau_f to tau is a common Markov
channel, so R_tau>=R_(tau_f). Equation SFR12 gives

\[
0\le R_\tau-R_{\tau/C}\le C_{\tau,C}\epsilon^2.
\tag{SFR13}
\]

In fact its leading coefficient is strictly positive: equality in
the conditional-variance contraction through a strictly positive
additional convolution would force the fine posterior perturbation
g_(tau_f) to be constant, whereas its coarse projection is -cos x.

Combining SFR11 and SFR13 proves that no finite constant depending
only on the fixed copy ages and coefficient bounds can give

\[
{\cal J}_\epsilon
\le K_{\tau,C}\,[R_\tau-R_{\tau/C}]
\]

for this frozen-prior class. An extra fixed factor 1/tau does not
repair the inequality. PFR's positive-part obstruction therefore
cannot be avoided merely by replacing the positive part by the
signed current in a generic finite-refinement comparison.

If desired, FPI can still be applied to the current's residual
label eta_i(w)=(q_i-A_0)ell(w), with zero extra floor; its covariance
is unchanged and its average is the exact negative-square coefficient.
The signed lower bound implies a positive-current integral at least
c epsilon, and the matched-statistic gain is consequently of first
order as well. This does not change the refinement conclusion.

## 5. What changed from the flat-density test

For flat P, the first-order covariance term integrates to zero.
Here its leading term is the uncolored density interaction

\[
{\Delta\epsilon\over2}
 \int P_\tau\,{\cal L}_{\tau,\ell}g_\tau
={\Delta\epsilon\over2}
 \int g_\tau\,{\cal L}_{\tau,\ell}P_\tau,
\]

where L_(tau,ell) has shifts tau w and measure ell(w)nu(dw).
With g_tau=-cos x and P_tau=1+B cos x, this is
Delta B kappa(tau)epsilon/4. It is exactly the leading coefficient
in SFR10. The signed obstruction is therefore an uncolored
density-production term. The common negative square is only
quadratic in the small posterior perturbation.

A potential that uses an uncolored density entropy or Fisher term
might interact with this contribution. Such a potential must retain
its own coefficient dependence, physical/copy derivative, and native
fine face. SFR does not prove that a bounded native potential of this
kind exists, and it does not rule one out.

## 6. Precise native scope

The frozen prior has all velocity moments (V=0), an actual common
bounded increment-even original row, an exact natural transformed
row at that prior, a genuine tempered ballistic copy, and literal
same-prior receiving values. The coefficient can be made continuous:
smooth the binary-dependent row at a sufficiently fine scale for
each fixed N so that its weighted L1 error is o(epsilon^3). Positive
copy densities and the posterior bounds keep the conditional rates
uniformly close to the displayed ones, so SFR11--13 persist.

It is NOT an actual positive-age BSC ordinary/recent mixture with
the fixed-horizon native CPB work bounds. No such trajectory is
constructed. The frozen spatial bit can oscillate microscopically;
this note does not show that it remains compatible with its actual
full stable evolution over a structural time interval.

Thus the result rules out a generic signed copy-refinement estimate
from frozen current/copy/moment premises alone. It does not refute
the target, the BSC source cancellation, or a genuinely time-integrated
native argument. The remaining mathematical action is to exploit
additional physical compatibility, or to construct a signed potential
that pays the density interaction while retaining a native fine face.

Sources read: TBC f23d3bc7796fb18dc49b423d1a43ad40fd456cfc;
DOP 998d6c31f1610640cf7a01d08b6c8466d52ad052;
PFR 89f3d23a049dfb2c843332b83a90841ddaf5787f;
FPI 7c211fe701e4b003838b52b2dd9523045e84c94d.
Written through the functioning GitHub connector after the local
runtime outage. No local computation is claimed.


## 7. A real-line realization with one fixed compact support

The circle observation is not essential. Here is a real-line version
with the same unwrapped TBC noise and a spatial support fixed BEFORE
epsilon decreases.

Let J_N=[-pi N,pi N] for an integer N, and put
rho_N(x)=rho(x)1_(J_N)/(2pi N). This is a probability density on R.
Keep the periodic bounded function f from SFR4. First use the
fractional duty cycle p_epsilon=1/2+epsilon f only as a calculation
device. At each copy age t define the real-line densities

\[
P_{N,t}=\rho_N*k_t^{\mathbb R},\qquad
g_{N,t}={(\rho_N f)*k_t^{\mathbb R}\over P_{N,t}},
\]

where k_t^R is the actual unwrapped TBC density. The formal posterior
is 1/2+epsilon g_(N,t). Its full signed current has the expansion

\[
{\cal J}_{N,\epsilon}
={\Delta\epsilon\over2}
  \int_{\mathbb R}P_{N,\tau}{\cal L}_{\tau,\ell}g_{N,\tau}
 +O(\epsilon^2).
\tag{SFR15}
\]

The remainder constant is uniform in N: bounded f and the relative
TBC derivative bounds give uniform bounds for g_(N,t) and its first
two derivatives at the two fixed positive copy ages.

The linear coefficient in SFR15 converges, as N tends to infinity,
to Delta B kappa(tau)/4, the circle coefficient in SFR10. To verify
this without a periodic-observation substitution, choose R_N tending
to infinity with R_N/N tending to zero. On the interval whose distance
to the boundary of J_N exceeds 2R_N, the rescaled densities
2pi N P_(N,t), and their first two derivatives, converge uniformly
to their periodic counterparts. The error is bounded by the tails
of |D^j k_t^R|, j<=2, outside R_N, which tend to zero because the
relative derivative bounds imply these derivatives are integrable.

The mass of the complementary output region is bounded by
C R_N/N plus the probability that |W_t| exceeds R_N, hence tends
to zero. The relative posterior derivative bounds give an integrable
uniform current majorant C min(|w|^2,1)ell(w)nu(dw) per unit
incoming mass. First truncate w to a finite annulus, use the
interior convergence, then remove the truncation with this majorant.
This proves the coefficient convergence and the corresponding
convergence of the risk integrals.

Choose and FIX one N=N_0 large enough that the coefficient in
SFR15 is at least Delta B kappa(tau)/8>0. This choice depends only
on the fixed parameters, not on epsilon. The support J_(N_0) is
thereafter fixed, so all its spatial moments have fixed bounds.

It remains to replace the fractional duty cycle by a literal bit.
Partition this fixed interval into cells of mesh eta. In each cell
choose its initial subinterval so that

\[
\int_{\rm cell}\rho_{N_0}(x)I(x)\,dx
=\int_{\rm cell}\rho_{N_0}(x)p_\epsilon(x)\,dx.
\tag{SFR16}
\]

The threshold exists by continuity and strict positivity of rho
inside the interval. The signed weighted discrepancy has zero mass
in each cell. For j<=2, subtract the value of
D^j k_t^R(o-x) at a cell endpoint. The bound on D^(j+1)k_t^R,
together with the relative first score on each cell, yields

\[
\left|D^j[(\rho_{N_0}(I-p_\epsilon))*k_t^R](o)\right|
\le C\eta\,P_{N_0,t}(o),\qquad j\le2,
\tag{SFR17}
\]

uniformly for ALL real outputs o and both fixed ages. Derivatives
of P_(N_0,t) satisfy the same relative bounds. Quotient differentiation
therefore makes the true binary posterior globally C2-close to the
formal one, with error at most C eta. Choose eta after epsilon so
that this is at most epsilon^3.

Define the same common row q=q_0+Delta I(x) on the support, and extend
it by any value in [q_0,q_1] outside. The conditional rates are still
exactly q_i at the frozen prior. Equations SFR15--17 then give

\[
{\cal J}_\epsilon\ge c\epsilon,\qquad
0\le R_\tau-R_{\tau/C}\le C\epsilon^2
\tag{SFR18}
\]

for a genuine real TBC observation and an actual binary tag on one
fixed compact prior. The refinement comparison is again a common
independent convolution. All velocity moments remain trivial
because V=0.

This strengthens only the statistical/operator diagnostic. It does
not construct a positive-age BSC mixture or satisfy the fixed-horizon
native field hypotheses. The limit order is: fix tau,C and the row
bounds; choose the interval N_0 once; decrease epsilon; choose the
binary cell mesh last. No increasing-support limit is hidden in
SFR18's constants.
