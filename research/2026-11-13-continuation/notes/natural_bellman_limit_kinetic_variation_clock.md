# A paid kinetic variation clock for the natural Bellman limit

Date: 2026-11-13 UTC. Author: /root/current_bound.
Abbreviation: **NKT**, version 1.
Status: auxiliary limiting semimartingale/variation statement; independent
audit requested. No classical transport derivative of the limit is claimed.

NGB pays the full ground-state centered increment of V_infinity but
does not identify a classical derivative of that continuous limit.
On its actual constructed Poisson law one can nevertheless define a
continuous kinetic variation remainder by symmetric physical jump sums.
Its variation, including a final-count weight, is linearly native-small.
This supplies a measure-valued field-work input, not a source sign.

## 1. Fixed objects and exact inputs

Fix alpha and j, NLA's actual full natural law Q, its marked even channel
and genuine product half, and NGB v2's SAME cutoff limit F=V_infinity.
Retain the original product birth S, tag I, and all full physical receivers.
Write d_j=C alpha+e_j+e_theta. The reward is r(t,z)=a(t)theta_tilde_j(t,x),
supported after T1. The pre-reward strip is [S,T1].

The established inputs are:

1. F is bounded and continuous in time/phase, 0<=F<=A(t)<=1,
   F(H)=0, and F(t,Z_t)+int_S^t r(s,Z_s)ds is a supermartingale.
2. Initial near-bit error and the reward error are <=C d_j.
3. On Q,
   E int_S^H int|D_g F|nu dw dt<=C d_j and
   E int_S^H Gamma_Q F dt<=C d_j.
4. The SAME D_g work bound holds on NGB's fixed actual natural
   even-channel tilt Q_gamma, with original-even perturbation
   b_gamma of size strictly below its control margin.

The scalar physical generator is well defined along these occupations
by the absolutely integrable PAIRED formula

\[
 L_QF(t,z)={1\over2}\int q_s(t,z,w)D_gF(t,z,w)\nu(dw).
 \tag{NKT1}
\]

It is not an unpaired absolutely convergent small-jump integral.
Its absolute value is <=C int|D_gF|nu. Similarly
L_b^gF=(1/2)int b_gamma D_gF nu is integrable on Q_gamma.

## 2. The full natural Doob--Meyer decomposition

Use the actual filtration of the initial data and the Poisson noises
constructing NLA's full process, enlarged by the immutable initial bit.
The natural transform is equivalent on each fixed finite horizon.
This filtration has no nonzero continuous local martingales: the original
construction uses only Poisson noises and initial randomness, and the
equivalent pure-jump likelihood does not create a continuous martingale
part.

The bounded supermartingale in Section 1 is of class D. Its decomposition is

\[
 F(t,Z_t)=F(S,Z_S)+M_t-A_t-\int_S^t r(s,Z_s)ds,
 \qquad A_S=M_S=0,
 \tag{NKT2}
\]

where A is predictable increasing and M is a martingale after the usual
localization. Its expected terminal mass is exactly

\[
 E_Q A_H=E_Q F(S,Z_S)-E_QY\le C d_j.
 \tag{NKT3}
\]

The field is continuous as a function of time/phase, and all physical
phase jumps are totally inaccessible, with absolutely continuous
compensators. Hence its process has no predictable jumps. The predictable
compensator A is therefore continuous. At every physical jump,
Delta M=Delta F=F(t,X_t,V_t+w)-F(t,Z_(t-)); at a rejected proposal,
both vanish.

The compensated physical jump integral with integrand Delta F is square
integrable by input 3. It has the same jumps as M. Their difference is a
continuous local martingale, hence zero. Thus

\[
 M_t=\int_{(S,t]}\int\Delta_wF(s,Z_{s-})
                [N^{phys}(ds,dw)-Q(s,Z_{s-},w)\nu(dw)ds].
 \tag{NKT4}
\]

This equality first holds locally; the finite bracket gives its usual
square-integrable version. No nonexistent classical equation for F has
been substituted into this argument.

## 3. Symmetric raw physical jumps and the kinetic remainder

For epsilon>0 define the finite-cutoff raw jump sum

\[
 J^\varepsilon_t=
 \sum_{S<s\le t,\ |\Delta V_s|>\varepsilon}
       [F(s,Z_s)-F(s,Z_{s-})].
\]

At any fixed incoming state, original increment evenness gives exactly

\[
 \int_{|w|>\varepsilon}Q\,\Delta_wF\,d\nu
       ={1\over2}\int_{|w|>\varepsilon}q_s D_gF\,d\nu .
\]

Input 3 and dominated convergence make its time integral converge in
L1, uniformly in the upper time endpoint. The compensated jump sums
converge in the mean-square maximal norm by the full bracket.
Consequently J^epsilon converges, uniformly in probability and in the
corresponding L1 maximal bound, to

\[
 J_t=M_t+\int_S^t L_QF(s,Z_s)ds.
 \tag{NKT5}
\]

Define the kinetic remainder as an ACTUAL path functional

\[
 B^{kin}_t=F(t,Z_t)-F(S,Z_S)-J_t .
\]

Combining NKT2 and NKT5, before the reward,

\[
 \boxed{\quad
 B^{kin}_t=-A_t-\int_S^t L_QF(s,Z_s)ds,\qquad S\le t\le T1 .
 \quad}
 \tag{NKT6}
\]

It is continuous and of finite variation. In particular

\[
 E_Q\,TV_{[S,T1]}(B^{kin})\le C d_j .
 \tag{NKT7}
\]

The word kinetic describes the remainder after the exact symmetric
physical jump sums have been removed. NKT6 does NOT identify it with
int(partial_t+v.grad_x)F dt, and does not assert that it is absolutely
continuous in time. A singular continuous component of A is retained.

## 4. The same actual remainder has a linear final-count bound

Let N_H^ev be NGB's full even-channel count, and use its fixed
gamma>1 tilt Q_gamma. Its density is
gamma^{N_H^ev} times a factor bounded above and below structurally.
The physical row becomes Q+(b_gamma g_+/g), including its full finite
receiving channel.

Under this equivalent law the local martingale in NKT4 acquires exactly
the finite-channel drift int L_b^gF dt. Hence NKT2 becomes, locally,

\[
 dF=dM^\gamma+L_b^gF\,dt-dA-r\,dt.
 \tag{NKT8}
\]

The drift correction is integrable by input 4. To justify expectation,
first localize the bracket and A. Since F>=0 and the reward is
nonnegative, the stopped identity gives
E_gamma A_stop<=1+E_gamma int|L_b^gF|. Fatou proves E_gamma A_H<infinity.
Now the stopped martingale family in NKT8 is dominated by an integrable
terminal variation plus bounded F/reward, so it is uniformly integrable.
Taking expectation at H is legitimate and yields

\[
 E_\gamma A_H
 =E_\gamma F(S,Z_S)-E_\gamma Y
                      +E_\gamma\int_S^H L_b^gF\,dt
 \le C d_j.
 \tag{NKT9}
\]

The initial distribution is unchanged, its F error is small, and the
SAME original decoder reward is small on this fixed controlled law.
No old-law compensator is silently retained as a new martingale drift.

Also E_gamma int|L_QF|<=C d_j by its same-field D_g work bound.
The exact final-count likelihood therefore gives

\[
 E_Q\gamma^{N_H^{ev}}
       [A_H+\int_S^H|L_QF|dt]\le C d_j,
\]
\[
 \boxed{\quad
 E_Q(1+N_H^{ev})\,TV_{[S,T1]}(B^{kin})\le C d_j .
 \quad}
 \tag{NKT10}
\]

Here A and B^kin are the baseline path functionals from NKT2/NKT6,
not freshly fitted compensators. The change of their expectations
was justified through NKT8.

## 5. Actual recent weighting and the HPA polynomial floor

For the SAME seeded recent weight with rate-a_* product count,

\[
 L_h(t-S)=e^{-(t-S)/h}
 +(a_*h)^{-1}\sum_{S<R_k\le t}e^{-(t-R_k)/h},
\]

one has L_h<=1+N_H^prod/(a_*h). The product count is at most N_H^ev.
Since the kinetic variation measure is continuous, its incoming and
outgoing age-weight versions agree at physical reset times. Thus

\[
 \boxed{\displaystyle
 E_Q\int_S^{T1}L_h(t-S)\,d|B^{kin}|_t
                 \le {C d_j\over h},\qquad 0<h\le1 .}
 \tag{NKT11}
\]

The same estimate holds for the control compensator A and for the
absolute paired-generator integral. This is a variation-measure bound;
it is not presented as an instantaneous phase-density trace.

After the prescribed native classical passage d_j<=C alpha.
On HPA's deterministic choice h=alpha^{1/2},
tau_min>=alpha^{1/8}, and G(Z_alpha)<=alpha^{-1/8}, the fully amplified
age/horizon integrated variation is at most C alpha^{3/8}.
All original residual errors are removed at fixed h and positive floor.
No source/observation timestamp has been exposed.

This makes a measure-valued kinetic-field term available in a current
whose proof actually permits such a term. It does not by itself justify
putting that measure on the instantaneous product birth, differentiating
the limit in x or t, or bounding the common-velocity commutator.

## Exact sources and remaining scope

- NGB v2: notes/natural_bellman_envelope_and_linear_recent_fidelity.md,
  2c07b3240b5265ba83bfe59e03f373e114d57ef8;
  independent audit 8ac242d53d00185ba2b939a3b97983435263110b.
- NLA v2: notes/natural_law_classical_reward_adjoint_and_linear_recent_fidelity.md,
  a0b78dd9cf86ae5c47327a3028c7754b878fd8e9;
  root audit 6b7015a0133bbf424508c04e403df55020babf74.
- HPA v1: notes/counted_harmonic_energy_and_polynomial_source_age_floor.md,
  51a5fcb9f517c62ea3155d1cd1c2315f6646427c;
  independent audit d7acd1328e5bb31a967205067c6a6ea31daf102e.
  All are under research/2026-11-13-continuation/.

The new content is NKT4--11 for the SAME natural Bellman limit, including
the exact count-weighted compensation change. It supplies no bound for
HVR's source minus full square or HSF's common-velocity transport term.
