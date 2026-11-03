# Finite variance bootstrap for reference-Kato coefficient errors

Date: 2026-11-03. Author: /root/communication.
Status: complete proper-class strengthening; independent audit requested.

This combines KQH's exact random-clock likelihood with the
profile-curvature reduction used in VBA. A finite bootstrap crosses
velocity regularity sigma/2 even when the action density b is
unbounded. The resulting additive forcing is bounded by sqrt(b);
its REFERENCE occupation is paid by the original Kato premise.

No uniform per-phase bound on b is assumed. No original-law
expected action is silently substituted for reference action.

## KVB1. Strengthened theorem and its exact scope

Retain exactly KQH1--2: one fixed measurable even additive reference,
the original measurable even full stable row, the classical
stopped-test convention, and
\[
 \sup_{t,z}E_{R^{t,z}}\int_0^h b(t-r,Z_r)dr
                        \le B h^\theta,\qquad 0<\theta\le1,
\]
where b is the full quadratic mark discrepancy and the supremum
includes every intermediate reference restart.

If 0<theta<1, the target's final cylinder satisfies
\[
 \boxed{\quad
 \alpha_{\rm KVB}
       =\frac{(1+\theta)\sigma}{2(1+\sigma)},\qquad
 \|f\|_{C^{\alpha_{\rm KVB}}}
       \le C(d,\sigma,\lambda,\Lambda,\theta)
          (1+B)^{N_\theta}(M+H).
 \quad}                                                \tag{KVB1}
\]
One nonoptimal explicit choice is
\[
                         N_\theta=\lceil3/\theta\rceil+4.
\]
If theta=1, the same reasoning gives every
alpha<sigma/(1+sigma), with a constant also depending on alpha.
The endpoint at theta=1 is not asserted.

The coefficient premise remains additional to the unrestricted
target. The finite power of B is not claimed optimal.

## KVB2. The Kato likelihood has a small L2 VARIANCE

KQH9--10, with p=2, give for kappa(h) below a structural constant
\[
 E_R Z_h^2\le(1-C\kappa(h))^{-1/2},
             \qquad E_R Z_h=1.
\]
Consequently
\[
                 E_R(Z_h-1)^2\le C\kappa(h)
                                      \le C B h^\theta.         \tag{KVB2}
\]
For a bounded actual terminal cutoff payoff F and any constant c,
\[
 |E_PF-E_RF|
   \le C\sqrt B\,h^{\theta/2}
                       \big(E_R|F-c|^2\big)^{1/2}.    \tag{KVB3}
\]
The exact full-row law P and its true local exits are those
constructed in KQH. This estimate uses a proved likelihood variance,
not an inference from total variation.

For larger kappa(h), boundedness still gives the trivial 2M bound.
When converting to a power h^delta', this costs at most
C M B^(delta'/theta) h^delta', since in that regime
h is at least a structural multiple of B^(-1/theta).

## KVB3. One subcritical improvement step

Suppose on a buffered cylinder the SAME original f already obeys
the equal-time estimates
\[
 |f(t,x,v)-f(t,x',v')|
 \le A_\delta[
      |x-x'|^{\delta\sigma/(1+\sigma)}
                       +|v-v'|^{\delta\sigma}],       \tag{KVB4}
\]
with 0<delta<1/2 and A_delta>=M. On a slightly smaller cylinder,
choose the terminal cutoff F exactly as in VBA3 and subtract the
value of f at the deterministic kinetic center.

Both velocity and position SQUARED exponents now lie strictly
below the stable moment threshold. The reference endpoint moment
bounds and the true endpoint-exit complement give
\[
                       E_R|F-c|^2\le C_\delta A_\delta^2 h^{2\delta}.
                                                               \tag{KVB5}
\]
For position this uses
2delta sigma/(1+sigma)<sigma and the integrated-noise scale;
for velocity it uses 2delta sigma<sigma. The outside probability
cost O(M^2h) is smaller than h^(2delta).

The original stopped comparison and KVB3 therefore give the local
approximation
\[
 |f-R_{t,h}G(t-h)|
 \le C(M+H)h+
       C_\delta\sqrt B\,A_\delta h^{\delta+\theta/2}.   \tag{KVB6}
\]
For any delta'<=delta+theta/2 with delta'<min(1,1/sigma),
the generalized first-derivative dyadic proof of VBA4 yields KVB4
with delta' on a further smaller fixed cylinder. The amplitude can
be chosen to satisfy
\[
 A_{\delta'}\le
 C_{\delta,\delta'}\left[
      M+H+\sqrt B\,A_\delta+M B^{\delta'/\theta}\right].
                                                               \tag{KVB7}
\]
The last term is the explicit large-action regime from KVB2.
Thus no B-dependent missing interval of scales is left behind.

At delta=1/2 use the critical truncated velocity moment from VBA6:
the squared payoff fluctuation is at most
C A_delta^2 h log(e/h). KVB6 is then replaced by
\[
 C(M+H)h+C\sqrt B\,A_\delta
               h^{(1+\theta)/2}\sqrt{\log(e/h)}.
\]
It implies KVB7 for every
delta'<(1+theta)/2. The full critical stable moment is never used.

## KVB4. A finite sequence reaches strict velocity regularity sigma/2

The audited KQD estimate starts KVB4 at
\[
                              \delta_0=\theta/2.
\]
Choose the fixed cap
\[
 \delta_{\rm cap}
   =\frac12+\frac14\min\{\theta,\ 2/\sigma-1\}.
\]
Since sigma<2,
\[
             \frac12<\delta_{\rm cap}<\min(1,1/\sigma).
\]
Starting from delta_0, increase the exponent by theta/4 at each
step, capped at delta_cap, and STOP at the first value strictly
larger than one half. If a step lands exactly at one half, the
critical logarithmic estimate above permits the next increase:
delta_cap<=1/2+theta/4<(1+theta)/2.

There are at most ceil(2/theta)+1 steps. Every smoothing step
therefore uses only subunit velocity Holder exponents and the
first-derivative local dyadic argument. Choose that finite number
of nested phase and time buffers in advance, between for example
(1/4,1) times B_(3/4)^2 and (3/8,1) times B_(5/8)^2.
All margins remain positive and depend only on theta and the
structural data.

At the last step there is an exponent beta_str with
\[
                       \sigma/2<\beta_{\rm str}<1
\]
such that the original f has a uniform local C_v^(beta_str) bound.
Iterating KVB7 gives
\[
              A_{\rm str}\le
 C(d,\sigma,\lambda,\Lambda,\theta)
                   (1+B)^{N_\theta-1}(M+H).          \tag{KVB8}
\]
To check the finite power, each step raises a previous B power
by at most one half, while the additional B^(delta'/theta) power
is at most B^(3/(4theta)). With at most ceil(2/theta)+1 steps,
the stated N_theta is a valid nonoptimal upper bound, including
the subsequent factor sqrt B.

The constants may deteriorate as theta tends to zero. No uniform
theta=0 conclusion is inferred.

## KVB5. Original curvature gives an additive forcing of size sqrt(b)

On a further smaller buffered cylinder, the strict velocity estimate
and bounded ORIGINAL exterior velocity values give
\[
                   \int|\delta_w^2 f|^2\nu(dw)
                                \le C(A_{\rm str}^2+M^2).
\]
Small marks use 2beta_str>sigma; all larger marks use |f|<=M.
The exact original operator difference therefore obeys
\[
                  |(L_k-L_a)f(t,z)|
                               \le C A_{\rm str}\sqrt{b(t,z)}.
                                                               \tag{KVB9}
\]
The right side is interpreted as an extended bound if b is infinite.
Its reference occupation is finite by the Kato premise. No claim
that b is pointwise bounded has entered.

The same original classical equation is now
\[
       \partial_t f+v\cdot\nabla_xf=L_a f+\widetilde h,
 \qquad |\widetilde h|\le H+C A_{\rm str}\sqrt b.
\]
Under the exact additive reference, Cauchy--Schwarz in probability
and elapsed time gives, uniformly from every incoming phase,
\[
 E_R\int_0^h\sqrt{b(t-r,Z_r)}\,dr
 \le\sqrt{h\,E_R\int_0^h b(t-r,Z_r)dr}
 \le\sqrt B\,h^{(1+\theta)/2}.                        \tag{KVB10}
\]
An own-exit restriction only decreases this nonnegative integral.

Use the true stopped ADDITIVE classical formula, retaining the
original exterior cutoff tail and the actual exit payoff. Its
occupation density pays the a.e. equation. KVB9--10 yield
\[
 |f(t,z)-R_{t,h}G_{\rm new}(t-h,\cdot)(z)|
 \le C(M+H)h+
               C A_{\rm str}\sqrt B\,h^{(1+\theta)/2}.
                                                               \tag{KVB11}
\]
This is a local equation/test argument. It does not transfer an
unbounded forcing through weak path convergence or replace a
source POSTfuture.

## KVB6. Final local smoothing and the possible integer velocity exponent

Put
\[
                  \delta_*=(1+\theta)/2.
\]
If theta<1, then delta_*<1. KVB11 is the local approximation
A_* h^(delta_*), with
\[
               A_*\le C(1+B)^{N_\theta}(M+H).
\]
VBA6's weighted second-derivative local smoothing applies, since
one can choose p with delta_* sigma<p<sigma. It gives
the exact position exponent
\[
                    \alpha_*=\delta_*\sigma/(1+\sigma).
\]

If delta_* sigma<1, the corresponding subunit velocity Holder
estimate and the reference moments give the time exponent alpha_*.
If delta_* sigma>1, the velocity derivative series converges and
has Holder exponent delta_* sigma-1; the reference velocity has
finite mean and zero mean increment. Taylor's linear term cancels
in expectation, exactly as proved in VBA6. The full time exponent
is again alpha_*.

There is no loss when delta_* sigma=1. Keep the exact position
exponent alpha_*=1/(1+sigma), obtained from its noncritical
first-derivative dyadic sum. For velocity, weaken the input to
any exponent beta' strictly between sigma/(1+sigma) and one.
The subunit dyadic argument gives C_v^(beta'), and
beta'/sigma>alpha_*. Its velocity-noise time cost is therefore
strictly better than h^(alpha_*). The position-noise, local
approximation and ballistic terms are unchanged. This proves
the exact full exponent in KVB1 also in this integer case.

If theta=1, KVB11 has order h. Apply the local additive smoothing
argument with any delta<1. It gives every
alpha<sigma/(1+sigma), with no endpoint assertion.

All final cutoffs fit between the last bootstrap buffer and the
original final target cylinder. The number of buffers is finite
and fixed by theta. No derivative norm of the individual f remains.

## KVB7. The explicit unbounded-action example becomes stronger

For KQH16's actual Borel even soft-cutoff row,
\[
                 b(v)\asymp\epsilon^2|v|^{-p},
                     \qquad 0<p<\min(d,\sigma),
\]
KQH18 proved theta=1-p/sigma. Therefore the new Euclidean exponent is
\[
                  \alpha_*=\frac{2\sigma-p}{2(1+\sigma)}.
                                                               \tag{KVB12}
\]
Its instantaneous quadratic mark action is unbounded and its L1
mark discrepancy is infinite at every active velocity. These
facts and the exact law construction are unchanged.

For p=sigma/2, valid at every d>=1 and sigma<2, the exponent becomes
3sigma/[4(1+sigma)]. The constant retains the Kato budget and
theta-dependent bootstrap constants; no unrestricted structural
constant is claimed.

## Exact dependencies and remaining limitation

* KQH: communication_reference_kato_quadratic_holder.md,
  e73a5d4ce6ca4801ca17d75a5edf3389830396ff.
* KQD: communication_reference_kato_dyadic_holder.md,
  5b2b6b9f3c92f63d13b9786ba39c952bc32364d0.
* Independent combined KQH/KQD audit:
  alternative_audit_reference_kato_holder.md,
  1e94da29200c19acc5a2df31545ef23ae7d57dbb.
* VBA: communication_variance_bootstrap_quadratic_holder.md,
  936cac40116b754cb58a40648755773ddd6a4080 — critical payoff
  variance, strict-velocity curvature reduction, and the full
  local smoothing lemma including velocity Taylor cancellation.

The new theorem uses an explicit stronger-than-target coefficient
premise. It does not derive the Kato budget from ellipticity,
two-anchor fidelity, or the original bracket. The unrestricted
research target remains unresolved.

