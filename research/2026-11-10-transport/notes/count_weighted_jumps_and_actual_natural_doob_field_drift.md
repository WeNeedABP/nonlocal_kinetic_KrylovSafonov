# Count-weighted jumps and the actual natural Doob field drift

Date: 2026-11-10 UTC. Author: `/root/old_prior_current`.
Abbreviation: **NCJ**. Status: auxiliary native corollary; audit requested.

CWF pays the original count-weighted clipped variation and live bit error
linearly. A further bounded-square product pays the complete count-weighted
jump sum at the same rate. Its optional-sum form transfers directly to the
natural Doob law, where it is the ACTUAL changed jump bracket. The full
additional Doob field drift is then paid at square-root rate. These bounds
are uniform in the ordinary/recent mixture's source age. Its separate
birth/death source and the copied transport current remain explicit.

## 1. Exact field, law, count and true exit

Use the frozen CWF setting on a fixed strip `[0,T]` with the original
strict future buffer. On the original common increment-even law, let

\[
 F_t=\operatorname{clip}_{[0,1]}
       W_j(t\wedge\tau_j,Z_{t\wedge\tau_j}),\qquad
 G_t=|F_t-I|,
 \tag{NCJ1}
\]

where `I` is immutable and `tau_j` is the original true exit, including
its overshooting value. Let `N_t` count the original genuine product
channel `J(v,dy)=g(v)r(y)dy` up to `t cap tau_j`, including an exiting
selected event. Set `g=epsilon r`, `r=c_m<v>^(-m)`, `m=d+sigma`.

Write the original stopped semimartingale decomposition as
`F=F0+M^F+B^F`. Its continuous predictable finite variation includes
the two clipping compensators. There is no continuous martingale part
in the stated pure-jump kinetic realization. All actual jumps of `F`,
including its exit jump, equal those of `M^F`.

CWF11--12, in the prescribed fixed-alpha then j-limit order, give

\[
 E\int_0^T N_{t-}\,d|B^F|_t
       +\sup_{t\le T}E[N_tG_t]
                      \le C_T\alpha+o_j(1).
 \tag{NCJ2}
\]

The corresponding unweighted clipped variation and full jump budget
are the original CPB/CFL inputs. No bound for a new posterior or a
receiving-state row is substituted for these native estimates.

## 2. The count-weighted full optional jump sum is linearly paid

Since `G` is affine in `F` for binary `I`, the product formulas for
`G^2` and then `N G^2` give, after localization,

\[
 \begin{split}
 E[N_tG_t^2]={}&
   2E\int_0^t N_{s-}G_{s-}(1-2I)\,dB_s^F\\
 &+E\sum_{0<s\le t}N_{s-}|\Delta F_s|^2
   +E\sum_{0<S\le t,\ J\text{ event}}G_S^2.
 \end{split}
 \tag{NCJ3}
\]

The final term is the actual POSTvalue at the selected event. It is
nonnegative and therefore favorable for an upper bound on the jump sum.
At such an event the exact algebra is
`Delta(N G^2)=N_pre Delta(G^2)+G_post^2`; no receiving term has been
counted twice. Since `G^2<=G` and `G<=1`, NCJ2 yields

\[
 \boxed{\quad
 E\sum_{0<s\le T}N_{s-}|\Delta F_s|^2
                        \le C_T\alpha+o_j(1).
 \quad}
 \tag{NCJ4}
\]

One may stop first when the count and compensators exceed a fixed level.
The martingale terms then have zero expectation by the original fixed-j
localization. The terminal term is bounded by the integrable `N_t G_t`,
the signed drift by the integrable weighted variation in NCJ2, and the
receiving term has its favorable sign. Fatou removes the localization.

Compensation identifies the same quantity with the full ORIGINAL
predictable jump bracket:

\[
 E\int_0^{T\wedge\tau_j}N_t\Gamma_q f_j(t,Z_t)dt
                      \le C_T\alpha+o_j(1),
 \quad
 \Gamma_q f(v)=\int|f(v+w)-f(v)|^2q(t,x,v,w)\nu(dw).
 \tag{NCJ5}
\]

The predictable stopped indicator retains a jump that causes the exit;
its dt version differs only on a null set. Every small and large mark
is present. This is not a truncated covariance estimate.

## 3. The optional sum becomes the actual changed bracket

Now apply GSR's natural ground-state transform with the same marked
product channel and initial product tilt `r0 g/a0`,
`a0=integral r0 g>0`. Its density relative to the original complete
product-start path law is

\[
 Z_t={g(V_t)\over a_0}
    \exp\left[-\int_0^t{L_qg\over g}(s,Z_s)ds\right],
 \qquad 0<Z_t\le B_T.
 \tag{NCJ6}
\]

The marked channel has constant rate `a=integral r g` under the new
law. Paths, marks, immutable tags and the original exit record have
not changed. Formula NCJ6 applies to every nonnegative full-path
functional, including the optional jump sums in NCJ4.

Let `N` now denote the full continued count when constructing the
ordinary/recent weight; before the original exit it equals the stopped
count of NCJ1. For every fixed `0<h<=1/2`,

\[
 W_h(t)=1-h+h e^{-t/h}
           +{1\over a}\sum_{S\le t}e^{-(t-S)/h},
 \qquad W_h(t-)\le1+N_{t-}/a.
 \tag{NCJ7}
\]

The same pointwise bound applies to SAC's capped-shot weights, uniformly
in their cap. For stopped field jumps, the count is always its PREvalue.
Thus, as one nonnegative functional of the very same path,

\[
 \sum_{s\le T}W_h(s-)|\Delta F_s|^2
 \le \sum_{s\le T}|\Delta F_s|^2
        +a^{-1}\sum_{s\le T}N_{s-}|\Delta F_s|^2.
 \tag{NCJ8}
\]

The unweighted native budget, NCJ4 and bounded likelihood NCJ6 show
that its expectation under the natural law is `C alpha+o_j(1)`.
Under that law the ACTUAL jump row is

\[
 q^g(t,x,v,dw)=q(t,x,v,w){g(v+w)\over g(v)}\nu(dw).
 \tag{NCJ9}
\]

Compensating NCJ8 under this new law therefore proves

\[
 \boxed{\quad
 E^g\int_0^{T\wedge\tau_j}
      W_h(t)\Gamma_{q^g}f_j(t,Z_t)dt
                       \le C_T\alpha+o_j(1),
 \quad}
 \tag{NCJ10}
\]

uniformly in `h` and in an optional shot cap. This is the new full
bracket itself. It is not obtained by calling the old compensator
unchanged, nor by discarding the transformed row's odd part or tails.

## 4. The complete additional Doob drift is paid at square-root rate

The actual stopped field decomposition under the natural law is

\[
 dF_t=dM_t^{F,g}+dB_t^{F,g},\qquad
 dB_t^{F,g}=dB_t^F+
 1_{\{t\le\tau_j\}}{\Gamma_q(g,f_j)\over g(V_t)}dt,
 \tag{NCJ11}
\]

where

\[
 \Gamma_q(g,f)(v)
    =\int[g(v+w)-g(v)][f(v+w)-f(v)]q(t,x,v,w)\nu(dw).
 \tag{NCJ12}
\]

This is the predictable jump covariation with the density martingale.
For fixed classical j the clipped field is velocity Lipschitz; the
small-mark product is integrable. The large-mark product is also
integrable because both factors are bounded. Alternatively the finite
cutoff formula passes using the Cauchy--Schwarz estimate below. Thus
NCJ11 is valid for the clipped semimartingale, not just a smooth test.
The old clipping variation is retained in `B^F`; its law change is
accounted for by the complete jump covariation, without a separate
unpaid clipping reaction.

In the expectation of the absolute added drift, retain the endpoint
`g(V_t)` in NCJ6. It cancels the denominator in NCJ11:

\[
 \begin{split}
 E^g\int_0^{T\wedge\tau_j}
 W_h{ |\Gamma_q(g,f_j)|\over g(V_t)}dt
 &\le C_T E\int_0^{T\wedge\tau_j}
                       W_h|\Gamma_q(g,f_j)|dt\\
 &\le C_T
 \left[E\int W_h\Gamma_qg\,dt\right]^{1/2}
 \left[E\int W_h\Gamma_q f_j\,dt\right]^{1/2}.
 \end{split}
 \tag{NCJ13}
\]

The first factor is bounded uniformly in h: `g` is globally bounded
with bounded gradient, so
`Gamma_q g<=C integral min(|w|^2,1)nu(dw)<infinity`, and the original
bounded-intensity count gives `E integral(1+N_t/a)dt<=C_T`.
The second factor is `O(sqrt(alpha))+o_j(1)` by the ORIGINAL
compensated form of NCJ8. Consequently

\[
 E^g\int W_h{ |\Gamma_q(g,f_j)|\over g(V_t)}dt
                         \le C_T\sqrt\alpha+o_j(1).
 \tag{NCJ14}
\]

All large marks and the full odd transformed action are included in
this expression. In particular this is not the estimate of only a
chosen small-mark drift in a truncated generator representation.

The old variation itself transfers linearly from CWF11 and its
unweighted version, using `W_h<=1+N/a` and NCJ6. Combining with
NCJ14 gives the actual changed-field estimate

\[
 \boxed{\quad
 E^g\int_0^T W_h(t-)\,d|B^{F,g}|_t
             \le C_T(\alpha+\sqrt\alpha)+o_j(1).
 \quad}
 \tag{NCJ15}
\]

It holds uniformly in the source age and shot cap. No accelerated
physical reset has been added in this note. Such an acceleration has
an extra finite-channel drift and needs its own ledger.

## 5. Precise mixture and exit interpretation

NCJ10 and NCJ15 are weighted work of the actual UNDERLYING natural-law
stopped field. The auxiliary mixture is not a new conservative law:
its own phase equation retains `m tensor eta-nu_h`, or SAC's capped
version. Product differentiation of its weight therefore still has
that full receiving birth and death. These source terms are not hidden
inside the native drift bound.

The work is stopped at the original true exit, with its exit jump
included. This does not assert that the un-stopped classical field has
small variation after exiting its prescribed box. For bounded fidelity
tests, the continued-count contribution after exit is at most
`C E^g[(1+N_T)1_(tau_j<=T)]`, which tends to zero by the bounded
path density, count second moment and original exit probability.
Any inverse-age factor in a separate source calculation is held fixed
while this native j-limit is taken. That is the original order of
limits, not a uniform assertion in all unbounded parameters at once.

Because all nonnegative integrands are bounded above by their versions
with weight `1+N/a`, the displayed bounds also hold for a specified
time-dependent choice of h in the WEIGHTED WORK. Differentiating such
a population has an additional age derivative, which SAC records
explicitly. This observation does not delete that derivative.

## Sources and remaining gate

- CWF, `native_count_weighted_fold_and_uniform_mixture_fidelity.md`,
  frozen `41e902b8db9f8a77f6255e2abbb16c97e4156c9e`, read completely;
  independent audit `c069203ce56402fc11bf375d545d49fe03fa2772`.
- CPB, `../../2026-11-09-signed-current/notes/classical_prelimit_common_folded_transport_bridge.md`,
  `9c264371414cff9e6206dfe9c9abb6c36147c00d`, for the original
  clipped jump decomposition, bracket and true-exit convention.
- GSR, `natural_ground_state_constant_reset_and_native_transfer.md`,
  `3e8d0d10144da0b1b380ba4f0c4e7e58f1cf2cf4`, for the precise common
  conservative natural law and bounded product-start likelihood.
- OMI, `ordinary_recent_mixture_native_copied_source_and_uniform_moments.md`,
  v1 `51e269ea8fb6e6f7dfc7bf9e7a33836274985475`, for the specified
  mixture weight and full phase source; the construction itself is BCM.
- SAC, `capped_source_shots_and_varying_age_logarithmic_comparison.md`,
  `f1048b449acebe68e47b8510fde681998bf7b572`, for the optional shot cap
  and its separate age/source derivative. The physical law is unchanged.

The new conclusion is the linear actual natural-law jump bracket and
square-root actual field drift, with uniform mixture age. It does not
pay a derivative at an independent copied receiver, a copied-posterior
refit for a different source, or the common transport/coefficient
current. The unrestricted target remains unresolved.
