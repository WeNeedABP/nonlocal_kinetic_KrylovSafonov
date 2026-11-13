# Native harmonic-posterior time scores from paid full jump energy

Date: 2026-11-13 UTC. Author: /root/smooth_baseline.
Abbreviation: **NTS**, version 3.
Status: candidate auxiliary time-score lemma with an actual-first-source extension, frozen for independent audit.
The signed physical covariance and the exact target remain unresolved.

## Exact inputs and scope

- PRC-T v1, 8c83514a9b0a49704523815c7dbedebbd58db243; its independent audit is 84deab47d369936422ebb7f783aa0be5031f3807.
- PRC-L v2, 1869d07b4d3dfd8eae17a05b2f88b0e8178f6049, including its bounded-harmonic-target moment envelope.
- NLA v2, a0b78dd9cf86ae5c47327a3028c7754b878fd8e9.
- HRP v1, 88bfb2c9942fcfa94a5e80361bd0f81c1bd87b71.
- GSR, 3e8d0d10144da0b1b380ba4f0c4e7e58f1cf2cf4.

Keep the original full forward population M_t and its same original even row q=q_s. Let s=g_S be the old Student ground, a(v,w)=s(v+w)/s(v), and Q_S=q a. Fix a classical native stage and its SAME bounded harmonic field 0<=U<=1:
(T+L_(Q_S))U=0 on the pre-reward strip.

Restrict to a bounded physical-time interval after the first-source strip and before reward starts. Keep the fixed positive Gaussian floor epsilon and bounded artificial horizons T_h. No first-source term appears on this interval. The original and natural laws are related only by the already-established exact ground-state path density.

The paid native energy, after this exact endpoint comparison, gives
\[
 {\cal E}_U:=\int dt\int M_t(dx,dv)\,s(v)
                  \int Q_S(t,x,v,w)|U_+-U|^2\nu(dw)
 \le C d_j.                                             \tag{NTS1}
\]
The same bound holds after integrating any fixed bounded horizon domain; U and the physical population are common to those horizons. Full large marks are included.

The new conclusion concerns the posterior of U itself. It uses the small native energy NTS1 and is therefore stronger in scope than simply claiming the result for an arbitrary bounded time-dependent target.

## 1. Exact density derivative and its correction

At fixed output O=(f,d), put tau=T_h-t and
\[
 K_t(x,v;O)=g_0(v)\rho(v-d)
       \varphi_\epsilon(f-x-\tau v).
\]
Here g_0 is the JBP endpoint ground before its output multiplier h(f).
It satisfies g_0<=C s and bounded logarithmic first and second derivatives.
The receiver rho has the established bounded relative derivatives.
The output multiplier obeys 0<h<=1 and is independent of t at fixed O.

Define
\[
 p=h\int M_tK_t,\qquad m=h\int M_t U K_t,\qquad u_U=m/p.
\]
Kinetic transport cancels on K_t. The exact forward/product identity and harmonic equation therefore give
\[
 \partial_t m
 =h\int M_t\{U L_q K_t+C_U(K_t)\},                    \tag{NTS2}
\]
where
\[
 C_U(K)(x,v;O)=
 \int q(t,x,v,w)(U_+-U)
       [K(x,v+w;O)-a(v,w)K(x,v;O)]\nu(dw).             \tag{NTS3}
\]
Indeed L_q(UK)-K L_(Q_S)U
equals U L_qK plus the displayed integral. The subtraction uses exactly
a(v,w)=s_+/s; it vanishes correctly when U is constant.

The identity is first read with symmetric small-mark truncation. The correction is absolutely integrable in output, time and marks by the estimate below, and the paired L_q K term has PRC-L's L1 limit. This supplies the full-mark identity without an unproved principal-value interchange.

## 2. The complete correction is small in L1

For |w|<=1,
\[
 \int dO\,|K(v+w;O)-a(v,w)K(v;O)|
       \le C_\epsilon s(v)|w|.                       \tag{NTS4}
\]
To prove this, split the ground change from the probability-kernel change.
The bounded logarithmic derivatives and g_0<=C s give
|g_0(v+w)-a(v,w)g_0(v)|<=C s(v)|w|.
The receiver translation has L1 difference at most C|w|. The Gaussian
translation by tau w has L1 difference at most C tau|w|/epsilon.
The remaining probability kernels have integral one. All bounds are
uniform in x,v and in the bounded horizon range.

On |w|>1, retain both full endpoints:
\[
 \int dO\,|K(v+w;O)-a(v,w)K(v;O)|
 \le g_0(v+w)+a(v,w)g_0(v)
 \le C s(v)a(v,w).                                    \tag{NTS5}
\]
This uses no Gaussian-shift moment at unbounded marks.

Drop h<=1, integrate the absolute value of NTS3, and use NTS4.
Since a is bounded above and below on small marks, Cauchy--Schwarz
in the actual measure M_t s(v)Q_S nu dt bounds the small part by
\[
 C_\epsilon {\cal E}_U^{1/2}
 \left(\int dt\int M_t s
          \int_{|w|<=1}|w|^2\nu(dw)\right)^{1/2}.
\]
All current masses and physical/horizon lengths are bounded.
For the large part, NTS5 and the uniformly bounded FULL natural
large-mark rate give the same estimate by Cauchy--Schwarz.
Thus, on the same physical/horizon domain,
\[
 \boxed{\quad
 \int dt\,dT_h\,dO\,
       \left|h\int M_t C_U(K_t)\right|
       \le C_\epsilon \sqrt{d_j}.
 \quad}                                                \tag{NTS6}
\]
No mark has been removed. In particular the small odd natural drift is
already included by the exact factor a in NTS3.

## 3. Time-score uniform integrability for the harmonic posterior

Write the frozen-target part of NTS2 as A_U=h int M_t U L_qK_t.
The argument of PRC-T applies verbatim to this term: the color indicator
there is replaced by U(t,x,v), a bounded parent multiplier. It is not
differentiated in this part of the decomposition.

For every fixed R>=1 and finite p_*>1, the marks |w|<=R satisfy the
same relative Lp estimate as PCT1. The full |w|>R part has L1 norm
at most C R^(-sigma). The denominator derivative p_t is the immutable
total-population derivative already treated in PRC-T.

Using
\[
 (u_U)_t=(A_U-u_U p_t)/p+
             \left(h\int M_t C_U(K_t)\right)/p,
\]
let 0<=e_obs<=1 satisfy integral p e_obs<=d' on the stated domain.
The finite-mark Holder estimate, the complete tail L1 estimate,
and NTS6 yield
\[
 \boxed{\quad
 \int p e_{\rm obs}|(u_U)_t|\,dO\,dt\,dT_h
 \le C_{\epsilon,R,p_*}(d')^{1-1/p_*}
        +C R^{-\sigma}+C_\epsilon\sqrt{d_j}.
 \quad}                                                \tag{NTS7}
\]
Keep epsilon,R fixed, send the native errors d',d_j to zero, then
send R to infinity. The left side tends to zero.

PRC-L provides L1 absolutely continuous moment densities and hence
the almost-everywhere quotient derivative. Alternatively NTS2 together
with PRC-T and NTS6 directly supplies the same L1 density derivative.
No uniform native derivative of U appears in NTS4--7.

For the actual receiver-average error, condition |U-bar U| on the SAME
current observation. Its mean is O(d_j) by HRP and the established
endpoint-ground comparison. NTS7 therefore pays its product with the
time derivative of the unrestricted harmonic posterior.

## 4. Scope retained

This is a postsource, pre-reward statement. During source activity
the additional quotient numerator is the literal U-weighted birth
density minus u_U times the total birth density. It requires a
separate source/current-prior absolute-continuity estimate.

The conclusion does not pay arbitrary endpoint terms, does not assert
a full Lp time score, and does not supply a sign for the remaining
physical row covariance. In an unrestricted weak-transport ledger,
the already-proved physical generator/bracket bounds and the exact
true-source/end faces must still be retained.

The new point is specific: the SAME native harmonic field's full paid
jump energy makes its time-dependent-target correction small in L1.
Thus the immutable-target finite-mark/tail argument extends to its
own posterior on the stated strip without uniform native U derivatives.

## 5. Full first-source-to-fine corollary for the actual family

This section uses one additional exact input: BUI v1,
bd07ccdd709b262bd5ed291d092da4fb573a9204. Its complete statement and proof
were read. PRC-T v2 (01d865c78150257734c8a7e86da6659aef12fd56) makes the
analogous extension for the immutable binary target.

For the SPECIFIC original conservative HBA/JBP first-source family,
keep all times from the zero-population edge to the pre-reward fine
endpoint. The paid energy NTS1 is available on this entire population:
the NLA/HRP native energy estimate and the exact ground-state endpoint
comparison include the actual product-born cohorts and their full
continuation.

The moment-density derivative now has the additional literal source
term
\[
 b_U=h\int B_t U K_t,\qquad b_O=h\int B_tK_t.
\]
The fixed normalizer, if displayed, is the SAME normalizer in both
densities and in p,m. Since 0<=U<=1,
\[
 0\le b_U\le b_O,\qquad
 |b_U-u_U b_O|\le b_O.                                 \tag{NTS8}
\]
No current-prior conditional error has been identified with a receiver
error in this inequality. It is merely the exact source quotient
numerator.

BUI applies to ANY bounded nonnegative current-output error e_obs.
For integral p e_obs<=d', it gives
\[
 \int b_O e_{\rm obs}
 \le C\delta+\omega(K)+C_{\epsilon,K,\delta}d',
 \qquad \omega(K)\longrightarrow0.                    \tag{NTS9}
\]
Its material assumptions are preserved: the cohorts continue
conservatively, cumulative source mass is monotone, the actual first
source has bounded rate, the current original phase measures have
the uniform positive moment, and the observation floor is fixed.

The physical finite-mark/tail proof in Sections 1--3 is pointwise in
the current population and does not require zero source; that
restriction was needed only to omit the additional density term.
Adding NTS9 to the same physical estimate therefore gives on the
ENTIRE actual first-source-to-fine domain
\[
 \boxed{\quad
 \int p e_{\rm obs}|(u_U)_t|
 \le C_{\epsilon,R,p_*}(d')^{1-1/p_*}
       +C R^{-\sigma}+C_\epsilon\sqrt{d_j}
       +C\delta+\omega(K)+C_{\epsilon,K,\delta}d'.
 \quad}                                                \tag{NTS10}
\]
First send the native errors d',d_j to zero at fixed
epsilon,R,K,delta; then increase R,K and decrease delta.
This is full-time uniform integrability against vanishing bounded
errors for the SAME native harmonic posterior.

At each fixed classical stage, PRC-L's harmonic moment construction
gives time L1 absolute continuity. Local time/output approximations
may use its fixed-stage derivatives; NTS10 is the uniform error
estimate and contains no such derivative constant.

The true source and endpoint terms of any complete weak-current
identity still have to be kept. This corollary pays the explicit
posterior-time-derivative error term; it neither signs the physical
covariance nor supplies a complete communication estimate.

Version record: v1 98d24d8bc2de0558361c2243b94357b7743c1173 is preserved.
Version 2 adds only the present full-time actual-source corollary and
updates the version/status lines. Sections 1--4 are unchanged.

Version 3 repairs only missing LaTeX escape characters in the displayed equations. Version 2 is preserved as d1456afc961f3102e60f2dc8931d4aeb62fd993b. The mathematical statements and proofs are unchanged.
