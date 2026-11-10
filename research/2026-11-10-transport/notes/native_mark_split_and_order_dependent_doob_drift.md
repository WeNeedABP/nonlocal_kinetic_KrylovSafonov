# Mark splitting sharpens native ground-state drift according to the stable order

Date: 2026-11-10 UTC. Author: /root/repository_recovery.
Abbreviation: **NMS**.
Status: auxiliary quantitative corollary; independent audit requested.
No copied-current, literal normal-trace, or target closure is claimed.

The full-mark entropy estimate in NCE gives a
D sqrt(log(e/D)) response for every 0<sigma<2. Splitting the
marks before applying Cauchy--Schwarz improves that rate. The
large-mark part uses the stronger original absolute-curvature input
and same-source even pairing directly. Only the small-mark part
needs the entropy weight.

This note was completed through the available GitHub tools after
the local executor became unavailable. It contains no new local
execution or numerical experiment.

## 1. Same native field, row, count and hypotheses

Use the exact NCE setting and its fixed-horizon bounds NCE3.
In particular,

    F_t=f(t cap tau,Z_(t cap tau)),
    f=clip_[0,1] W,
    G_t=|F_t-I|,
    A_t=1+N_t^tau,

where I is immutable, tau is the original true exit and N^tau
counts the genuine original product source through that exit,
including a selected exiting event. The complete original row is

    lambda<=q(t,x,v,w)<=Lambda,
    q(t,x,v,w)=q(t,x,v,-w),
    nu(dw)=|w|^(-d-sigma)dw.

All receiving values below are the actual clipped values, including
those outside the original box. The native input in NCE3 supplies

    E int A_t G_t dt
       +E int_(t<tau) A_t A_f(t,Z_t)dt <= C D,              (NMS1)

together with the old variation, selected receiving and initial/live
bounds needed for NCE's counted entropy identity. Here

    A_f(v)=int |delta_w^2 f(v)|nu(dw).

At a live phase write G_v=|f(v)-I| and G_(v+w)=|f(v+w)-I|.
NCE7, with its true postevent count ledger, gives for every
0<epsilon<=1

    E int_(t<tau) A_t int
      |Delta_w f|^2/(G_v+G_(v+w)+epsilon) q nu(dw)dt
            <=C D L_epsilon,
    L_epsilon=log[(1+epsilon)/epsilon].                      (NMS2)

The same original law, field, count, tag and receiving version are
used in NMS1 and NMS2.

Let b be any fixed bounded globally Lipschitz velocity function.
The response to estimate is

    J_b=E int_(t<tau) A_t int
                       |Delta_w b| |Delta_w f|q nu(dw)dt.    (NMS3)

Its constants may depend on the bound and Lipschitz constant of b.
In the ground-state application b=g.

For 0<D<=1/2 put

    ell_D=log(e/D),

and define

    Phi_sigma(D)=1,                              0<sigma<1,
                 1+log ell_D,                    sigma=1,
                 ell_D^(1-1/sigma),              1<sigma<2.

We prove

    J_b <= C_(T,b,sigma) D Phi_sigma(D).                    (NMS4)

The order sigma is fixed. No constant uniform as sigma tends to
one or two is asserted, and no optimality claim is made for the
remaining logarithmic losses.

## 2. Large marks use integrable first differences and curvature

For 0<rho<=1 define the nonnegative even weight

    H_rho(w)=min(|w|,1) 1_(|w|>rho).

Boundedness and Lipschitz continuity give

    |Delta_w b|<=C_b min(|w|,1).

Binary affinity and nonnegativity give the pointwise estimate

    |Delta_w f|=|G_(v+w)-G_v|<=G_v+G_(v+w).

Hence the contribution J_(b,>rho) to NMS3 is bounded by

    C_b E int A_t int H_rho q
                              [G_v+G_(v+w)]nu(dw)dt.

Original increment evenness, at the SAME incoming phase, gives

    int H_rho q G_(v+w) dnu
       =G_v int H_rho q dnu
           +(1/2)int H_rho q delta_w^2 G_v dnu.

Since delta_w^2 G=(1-2I)delta_w^2 f and 0<=H_rho<=1,

    int H_rho q G_(v+w)dnu
       <=C G_v B_sigma(rho)+C A_f(v),                      (NMS5)

where one may take

    B_sigma(rho)=1+int_rho^1 r^(-sigma)dr.

The additive constant includes the entire |w|>1 tail. Explicitly,

    B_sigma(rho)<=C_sigma,                    sigma<1,
                  1+log(1/rho),              sigma=1,
                  C_sigma rho^(1-sigma),     sigma>1.

Thus NMS1 proves

    J_(b,>rho)<=C_b D B_sigma(rho).                        (NMS6)

There is no source-receiver symmetry assumption. The coefficient
is not moved to the receiving velocity, and no high velocity moment
is introduced.

When 0<sigma<1 the same argument applies directly with

    H_0(w)=min(|w|,1),

because its stable integral is finite. It already proves J_b<=C_b D
at those orders, without using the entropy estimate.

## 3. The small-mark receiving factor gains a power of rho

On |w|<=rho, |Delta_w b|^2<=Lip(b)^2 |w|^2. Define

    F_(epsilon,rho)
      =E int_(t<tau) A_t int_(|w|<=rho)
          |Delta_w b|^2
             [G_v+G_(v+w)+epsilon] q nu(dw)dt.

Use the even weight

    K_rho(w)=|w|^2 1_(|w|<=rho).

Its original receiving identity is

    int K_rho q G_(v+w)dnu
      =G_v int K_rho q dnu
          +(1/2)int K_rho q delta_w^2 G_v dnu.

Now

    int K_rho q dnu<=C rho^(2-sigma),
    0<=K_rho<=rho^2.

Consequently NMS1 and the bounded expected count occupation give

    F_(epsilon,rho)
       <=C_b[(D+epsilon)rho^(2-sigma)+D rho^2].              (NMS7)

The curvature term has the extra rho^2, rather than only a
constant. The departure/receiving deficit gives the other
rho^(2-sigma) term. Both are needed in the calculation.

Cauchy--Schwarz against the same original path-time-mark measure,
with the denominator in NMS2, yields

    J_(b,<=rho)
      <=C_b sqrt{
          D L_epsilon
          [(D+epsilon)rho^(2-sigma)+D rho^2]
                    }.                                     (NMS8)

No restricted-energy bound stronger than NMS2 is assumed; its
nonnegative full-mark integral simply bounds the restricted one.

Choose epsilon=D. Since rho<=1 and sigma>0,

    J_(b,<=rho)
       <=C_b D sqrt(ell_D) rho^(1-sigma/2).                  (NMS9)

This estimate includes all infinitely many small marks. At each
fixed classical prelimit the product is locally integrable, and
NMS8 supplies the native integrated bound.

## 4. Balance at the critical logarithmic mark scale

For sigma>=1 choose

    rho=ell_D^(-1/sigma).

For 1<sigma<2, the large response in NMS6 is at most

    C_b D ell_D^((sigma-1)/sigma),

whereas the small response in NMS9 is at most

    C_b D ell_D^(1/2)
              ell_D^(-(1-sigma/2)/sigma)
      =C_b D ell_D^(1-1/sigma).

The two exponents agree. At sigma=1 the small response is O(D),
and the large response is O(D[1+log ell_D]). Together with the
direct subcritical-order argument, this proves NMS4.

For comparison, the log exponent 1-1/sigma is strictly less than
1/2 for every fixed sigma<2. At sigma=1 the loss is only an
iterated logarithm. Below one the absolute first-mark weight is
integrable and no logarithm is needed.

If D=0, fix any epsilon>0 in NMS2. Its nonnegative energy is zero,
so J_b=0 by NMS8 and the nonnegative large-mark bound, or directly
by NCE11. The logarithmic notation is not used at D=0.

## 5. Consequence for the actual changed field

Take b=g, where g is the fixed natural Student ground state or
one fixed faster Student weight allowed by NCE. Its product-start
likelihood is

    Z_t=g(V_t)/a_0 * exp[-int_0^t V_g],
    V_g=L_qg/g>=-C_g,
    Z_t<=B_(T,g).

Under the changed law the selected product source has the fixed
constant reset rate a=int r g. For its ordinary/recent mixture,

    W_h(t)=1-h+h exp(-t/h)
            +a^(-1)sum_(S<=t)exp[-(t-S)/h],

the pre-exit pointwise bound is

    W_h(t-)<=1+N_(t-)/a<=C_a A_(t-),

uniformly in 0<h<=1/2. Counts are compared on the same path; before
the original exit the full continued count and N^tau coincide.

The actual changed semimartingale drift of the same stopped
clipped field is

    dB^(F,g)=dB^F
       +1_(t<=tau) Gamma_q(g,f)/g(V_t) dt.

NCE's exact current-time density cancellation therefore gives

    E^g int W_h |Gamma_q(g,f)|/g(V_t) dt
       <=C_(T,g) E int A_t |Gamma_q(g,f)|dt
       <=C_(T,g) J_g.

The old variation transfers linearly. Since Phi_sigma(D)>=1,
NMS4 proves the actual full-drift estimate

    E^g int_0^T W_h(t-) d|B^(F,g)|_t
          <=C_(T,g,sigma) D Phi_sigma(D).                    (NMS10)

Every receiving tail and the actual exit jump remain in this
calculation. A transformed large-mark rate is not declared
uniformly bounded. In particular NMS10 applies to each fixed
fast weight using its bounded path likelihood, even when its
pointwise transformed tail rate is unbounded.

As in NCE/NCJ, NMS10 is work of the underlying changed stopped
field. It is not the separate immigration/death term of the
auxiliary mixture. A deterministic prescribed varying age is
allowed in the nonnegative work weight by its pointwise count
bound, but differentiating that population retains its age
derivative. No accelerated physical reset is added here.

The actual unweighted jump bracket remains O(D), and NCE's actual
relative jump energy remains O(D log(1/epsilon)). This note does
not assert that mark splitting improves either of those separate
statements.

## 6. Native order and exact scope

At the actual classical prelimit, use

    D_j=C alpha+epsilon_j(alpha),
    epsilon_j(alpha)->0 at fixed alpha.

For sigma>=1 choose the entropy regularizer epsilon=alpha and
the cutoff rho=[log(e/alpha)]^(-1/sigma) before sending j to
infinity. Apply NMS6 and NMS8 with D_j in their native inputs.
After the fixed-alpha limit this gives

    C alpha Phi_sigma(alpha).

For sigma<1 use the direct NMS6 argument, obtaining C alpha
without a singular regularizer. All old exit errors are removed
in their original order. There is no uniform claim over a
varying fast-weight exponent, varying physical acceleration, or
unpaid copied receiver.

In particular b in NMS3 is a fixed bounded Lipschitz VELOCITY
multiplier. It is not an arbitrary rough row coefficient and
cannot be replaced by a conditional copied covariance. The
estimate pays the ground-state drift precisely because its
multiplier g meets that regularity and its endpoint cancels.

The unrestricted target, same-prior copied covariance and
literal Borel normal trace remain unresolved.

## 7. Exact evidence and provenance

- NCE, counted_entropy_even_receiving_bound_and_sharp_doob_drift.md,
  exact blob 29007ef3adf3fde811316d60c5235b257d13a6de.
  Its counted entropy and endpoint cancellation were reconstructed
  in the separate audit
  independent_audit_counted_entropy_and_sharp_doob_drift.md,
  blob 5b58934786cfcdbcda44dfb4c46fe6fb2efd7546.
- CWF, native_count_weighted_fold_and_uniform_mixture_fidelity.md,
  41e902b8db9f8a77f6255e2abbb16c97e4156c9e:
  original count-weighted live/curvature work.
- NCJ, count_weighted_jumps_and_actual_natural_doob_field_drift.md,
  224316496e8306991e45c30dd9b261adbc79bb2b:
  same stopped field and actual new drift.
- DCF, decaying_count_overshoot_and_uniform_recent_phase_fidelity.md,
  8fcbbfec4c3cc6521ca3dd6c6aede7837c5d5002, Section 7:
  fixed-fast-weight count inputs.
- GSR, 3e8d0d10144da0b1b380ba4f0c4e7e58f1cf2cf4, and
  FGT, fae39520f1f63fe17a4e092914784ccfa9e8b9be:
  exact fixed product-start likelihoods.
- The regularized entropy mechanism originates in archived EMR,
  research/2026-11-03-evening/defect_entropy_moving_cutoff_residual.md,
  badd6e46f0e7380cf14d952d7efcbc87311aee0f.

The mark split and order-dependent rates above were derived during
the independent NCE audit. The NCE author checked the split algebra
separately before this note was frozen; a scoped independent audit
of this full corollary is still requested.
