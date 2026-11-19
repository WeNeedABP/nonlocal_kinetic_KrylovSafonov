# A complete logarithmic-receiver score bound with explicit source height

Date: 2026-11-18 UTC. Author: /root/native_current.
Identifier: **NLG31**, version 1.
Status: complete scalar and full-source Gaussian inequality for
1<sigma<2; independent audit requested. Propagation and the exact
target remain open.

Keeping the exponential's true logarithmic tangent is stronger than
first replacing it by an arbitrary powered bounded feature. It gives
a complete source bound at every height. There is no unestimated
low-source current in this note; the remaining loss is an explicit
height weight.

## 1. Same law, full receivers and the true exponential tangent

Use NFC31's actual common CPB law, the amplified F>=0, and

\[
 bF\le-c_F A_F,\qquad q_0\le q\le q_1,\qquad
 h=e^{-kF}\in(0,1],\quad u=kF=-\log h .
 \tag{NLG1}
\]

For a Gaussian observer G and a physical paired mark write

\[
 R_\pm=e^{-b/2\pm\xi},\qquad
 b=w^TAw,\quad \xi=a.w,\quad
 A=L^T\Gamma^{-1}L,\quad
 a=L^T\Gamma^{-1}(y-z),\quad \kappa^2=\operatorname{tr}A .
\]

Let x=h_+/h, y=h_-/h. The two uses of y (output and receiver ratio)
are distinguished by context in this displayed local notation.
The global cap gives x,y<=exp(u). The exact physical-plus-live
current, after extracting Gh/2, is bounded below by the mark integral of

\[
 {\cal T}
 =q[R_+x+R_-y-2-\log(xy)]
                    +2c_F|\log(xy)|.                 \tag{NLG2}
\]

Indeed \(\log(xy)=-k\delta_w^2F\).
The material term is \(-kh\,bF\), and the original paired generator
of F supplies the logarithmic tangent in NLG2. No own-color
generator is identified with the fold at its receivers.

The last term is nonnegative and may be retained. The scalar estimate
below already follows after dropping it.

## 2. Exact capped Fenchel minimum

Put f(s)=s-1+exp(-s) for s>=0. For R>0,

\[
 \inf_{0<x\le e^u}\{Rx-1-\log x\}
       =\log R+f((-\log R-u)_+).                     \tag{NLG3}
\]

The minimizer is x=min(R^{-1},e^u). Therefore the exact minimum of
the first term of NLG2, divided by q, is

\[
 M(b,t,u)=
 -b+f((b/2+t-u)_+)+f((b/2-t-u)_+),
 \qquad t=|\xi|.                                     \tag{NLG4}
\]

In particular M(0,t,u)=f((t-u)_+)>=0 for every sender height u.
Unlike an unrestricted powered-feature tangent, this undamped
logarithmic-receiver minimum has no negative small-score interval.

As a function of b, M is nonincreasing with derivative in [-1,0]
where it is differentiable, and its limit at infinity is -2(1+u).
Consequently

\[
 M(b,t,u)\ge f((t-u)_+)-b,\qquad
 M(b,t,u)\ge-2(1+u).
\]

Combining the two useful regions gives

\[
 {\cal T}\ge
 q_0 f((|a.w|-u)_+)\,1_{\{w^TAw\le1+u\}}
                  -Cq_1\min(w^TAw,1+u).             \tag{NLG5}
\]

The same inequalities hold at the finitely many scalar kinks by
continuity. Full genuine receiver ratios, including arbitrarily small
positive x or y, have been minimized.

## 3. The exact stable coefficient and the complete damping payment

Assume 1<sigma<2. The one-dimensional positive integral is

\[
 {\cal J}_\sigma(u)
 =2\int_u^\infty f(t-u)t^{-1-\sigma}dt
 ={2\over\sigma(\sigma-1)}
      \int_0^\infty e^{-s}(u+s)^{1-\sigma}ds .
 \tag{NLG6}
\]

Two integrations by parts, or Tonelli applied to
f(t)=\int_0^t(1-e^{-s})ds, prove the identity. Its endpoint
value is \(2\Gamma(2-\sigma)/[\sigma(\sigma-1)]\).
In particular

\[
 c_\sigma(1+u)^{1-\sigma}
 \le {\cal J}_\sigma(u)
 \le C_\sigma(1+u)^{1-\sigma}.                         \tag{NLG7}
\]

Projection of the full isotropic stable measure gives

\[
 \int f((|a.w|-u)_+)\nu(dw)
       =c_{d,\sigma}|a|^\sigma{\cal J}_\sigma(u).
 \tag{NLG8}
\]

There are two complete errors in replacing NLG5 by NLG8. First,

\[
 \int\min(w^TAw,1+u)\nu(dw)
                   \le C\kappa^\sigma(1+u)^{1-\sigma/2}.
 \tag{NLG9}
\]

Second, since f((|a.w|-u)_+)<=|a||w| and
w^TAw>1+u implies |w|>sqrt(1+u)/kappa,

\[
 \int_{\{w^TAw>1+u\}} f((|a.w|-u)_+)\nu(dw)
 \le C|a|\kappa^{\sigma-1}(1+u)^{(1-\sigma)/2}.        \tag{NLG10}
\]

This is where sigma>1 is used again: the full first power of the
large mark is integrable over that exterior region.

Write X=|a|/[kappa sqrt(1+u)]. The positive term in NLG8 and the
error NLG10 have the common prefactor
kappa^sigma(1+u)^{1-sigma/2}, followed respectively by cX^sigma
and CX. Young's inequality absorbs half the first into the second.
Thus the complete all-mark estimate is

\[
 \boxed{\quad
 \int{\cal T}\nu(dw)
 \ge {c|a|^\sigma\over(1+u)^{\sigma-1}}
          -C\kappa^\sigma(1+u)^{1-\sigma/2}.
 \quad}                                             \tag{NLG11}
\]

Every constant depends only on the stated structural parameters.
There is no near-cap condition, no receiver cutoff, no unrecorded
large-mark term, and no dependence on k or the classical derivative
bounds. The still-positive strict-curvature term in NLG2 was not
needed for NLG11.

## 4. The full observed source statement

Let P_i be the original-bit populations observed with the common
weight h, and use the bounded Brier derivatives beta_i. Put

\[
 d\omega=\sum_i \beta_i(y)G(y-z)h(z)\,d\mu_i(z)dy,
 \qquad \omega(\text{all})=E.
\]

The complete physical/live derivative at frozen covariance obeys

\[
 J\ge {c\over2}\int
           {|a|^\sigma\over(1+u)^{\sigma-1}}d\omega
       -C\kappa^\sigma\int(1+u)^{1-\sigma/2}d\omega .
 \tag{NLG12}
\]

This is a full-source score reserve with a stated source-height
weight. It replaces neither its first term by an observed Fisher
moment nor its second term by C kappa^sigma E without proof.
If actual stops are added, their literal receiving secants are
separate. The true CPB box term tends to zero at fixed alpha under
the original exponential barrier convention.

## 5. Two exact integrability consequences and the remaining clock

Because beta_i<=1, the reference measure
\(\sum_iG\,d\mu_i\,dy\) has mass at most one and the density of omega
with respect to it is beta_i exp(-u). Hence

\[
 \int u\,d\omega\le E\log(1/E),\qquad
 \int(1+u)^a\,d\omega
          \le E[1+\log(1/E)]^a,\quad0<a\le1.           \tag{NLG13}
\]

For the first inequality, u<=-log(beta_i exp(-u)), then use
concavity of -s log s on the finite reference measure; an absent
mass can be added with density zero. The second is Jensen.

Let V=log(4/E). Gaussian exponential moments also give

\[
 \int |a|^2d\omega
 \le C\kappa^{2-\sigma}V^{\sigma/2}
       \int {|a|^\sigma\over(1+u)^{\sigma-1}}d\omega
                                      +C\kappa^2E.   \tag{NLG14}
\]

To prove it, the joint exponential moment
\(\int \exp[u/2+|a|^2/(8\kappa^2)]d\omega\) is uniformly bounded:
the exp(u/2) factor is paid by h=exp(-u), and the remaining
standardized Gaussian moment is structural. Split at
u+|a|^2/kappa^2=C V. On the central part the factor
(|a|/kappa)^{2-sigma}(1+u)^{sigma-1} is at most C V^{sigma/2}.
The exponential tail pays C kappa^2 E after enlarging C.

For a Gaussian covariance decrease -vLL^T, the exact heat derivative
is -(v/2)[M_2-kappa^2E]. NLG12--14 therefore permit absorption of
that derivative if

\[
                    v\kappa^{2-\sigma}V^{\sigma/2}
                         \le c .
 \tag{NLG15}
\]

The adverse remaining height clock is
C kappa^sigma E V^{1-sigma/2}. This is a real term. It is stronger
than leaving an arbitrary signed low-source current, but it is not
FLC's uniform full-score premise. In particular the elementary
logarithmic Gramian bootstrap does not close merely by copying its
old exponents: the extra source-height factor is critical in that
calculation. No propagation or target theorem is claimed here.

## Frozen sources

- NFC31 v1, native_common_fold_strict_curvature_near_cap.md,
  56d129073524b79e267918b34ce2af341689fe97.
- CFR31 v1, root_common_fold_bounded_exponential_current.md,
  f90baeb3bc9fbc4d07eb387a0014198c73a03b51.
- NFS28 v1, product_near_cap_fractional_gaussian_score_reserve.md,
  9495f8d5f316ed7a139eb4075090b355b61a8dbe, and matching audit
  3ccfb17c7f494ee78616703d65bea6612d786e3b.
- FLC28 v2, receiving_fractional_score_logarithmic_covariance_closure.md,
  293c164493fe52c2a5ad313c9d32cfc1dc6e42a0.

