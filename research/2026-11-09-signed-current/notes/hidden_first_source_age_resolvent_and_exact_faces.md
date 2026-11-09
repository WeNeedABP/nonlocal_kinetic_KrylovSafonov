# Hidden first-source ages: the exact resolvent and every face

Date: 2026-11-09 UTC. Author: `/root/coefficient_potential`.
Abbreviation: HSA.
Status: **written auxiliary same-law identity; independent audit requested**.

The useful feature of the exponential age is that its interior arrival
measure is exactly a scalar multiple of its occupation measure, before
and after any common observation. The birth prior remains different.
No propagation of a product density or copied posterior score is claimed.

## 1. One actual first source and the complete selected record

Use the common Hunt law and immutable bit `I` from FPC. Choose a fixed
birth interval `[a,b]` and terminal time `T>b`, all strictly inside the
common-family horizon. Let `S` be the first selected actual source in
`[a,b]`, and write `E={S<=b}`. More generally `E` may include an event
known at `S`, such as the prebirth alive indicator from GCN. Selection
must not condition on a future continuation event.

Keep the original phase after `S`, with its original common row `q` and
exact transport `X'=V`. This note does not stop the descendants at a
new exit. Any original true exit that was used to select the birth is
retained in the selected record; this cannot be forgotten when applying
an additional pre-exit native bound later.

Let `B` be the true birth measure on physical time, phase and tag:

    int phi dB=E[1_E phi(S,Z_S,I)].                    (HSA1)

It uses the TRUE receiving value of the source jump. For the genuine
product source of FPC,

    B(ds,dx,dv,di)=kappa 1_[a,b](s)
                   m_s(dx,di) r(v)dv ds,            (HSA2)

where `m_s` retains first-event survival and any predictable prebirth
alive indicator. Formula HSA2 requires the retained selection to be
independent of the receiving velocity conditional on that prebirth
record, or to be a fixed receiver submark absorbed into the normalized
density `r` and rate `kappa`. An arbitrary post-jump `F_S` event may
destroy this product factor. The general identities HSA3--11 remain
valid for any selection known at `S`, with its actual birth measure
HSA1. The product factor is exact only at birth. Write
`p_i=B(I=i)` and `p=p_0+p_1<=1`.

## 2. A general deterministic age survival function

Let `k:[0,infinity)->[0,1]` be absolutely continuous, nonincreasing,
with `k(0)=1`. Define the finite occupation, interior arrival and
terminal measures

    int F dM_k
      =E[1_E int_S^T k(t-S) F(t,Z_t,I)dt],

    int F dA_k
      =E[1_E int_S^T [-k'(t-S)]F(t,Z_t,I)dt],

    int F dE_k
      =E[1_E k(T-S)F(T,Z_T,I)].                      (HSA3)

The physical time is part of all three records; `S` is hidden. These
definitions include the actual support edges `S<=t<=T` and the
time-dependent birth support `[a,b]`. There is no artificial extension
of a cohort before its birth or after `T`.

For every bounded smooth test `phi(t,x,v,i)` with a justified full-tail
Dynkin formula,

    int (partial_t+v.grad_x+L_q)phi dM_k
          +int phi dB-int phi dA_k-int phi dE_k=0.    (HSA4)

Proof: apply the product rule to
`k(t-S)phi(t,Z_t,I)` on the ACTUAL interval `[S,T]`, condition at
the stopping time `S`, multiply by `1_E`, and then average. Compact
localization can be removed for bounded tests with integrable full
generator. The possible source jump at `S` contributes only through
its true post-jump birth value in HSA1. In the time integral, `t>S`
is predictable and the original row remains `q`; no row is generated
by averaging over source times.

The measure version of HSA4 is

    partial_t M_k+div_x(v M_k)
       =L_q^* M_k+B-A_k-E_k,                        (HSA5)

where the measures are extended by zero outside their stated physical
time supports. The terminal measure is supported at `t=T`. Thus HSA5
also states the distributional edge convention rather than hiding a
terminal boundary in an integration-by-parts step.

There is a pathwise no-count domination:

    0<=M_k(dt,dz,di)<=dt mu_t(dz,di).                (HSA6)

At most one selected birth contributes to a given original path.
Choosing the test `1_(I=i)` in HSA4 gives exact tag mass balance

    p_i=A_k(I=i)+E_k(I=i),             i=0,1.        (HSA7)

All these statements hold for finite measures without normalization
by a possibly small source-time fiber.

## 3. Uniform random arrival ages and their tapering occupation

For an independent uniform age `U` on `[h,2h]`, choose the survival
function

    k_h(u)=1                          for 0<=u<=h,
           (2h-u)/h                 for h<u<2h,
           0                         for u>=2h.

Assume `b+2h<T`. Then `E_k=0`,

    A_k=Law[1_E;(S+U,Z_(S+U),I)],
    M_k=E[1_E int_0^U delta_(S+u,Z_(S+u),I)du],
    M_k(total)=(3h/2)p.                              (HSA8)

This is precisely the birth/arrival convention in SAD's uniform-age
record. The arrival rate is `1/h` on ages `[h,2h]`, while the occupation
weight decreases to zero there. Thus one must NOT assert a uniform
measure bound `A_k<=C M_k/h`: its age-wise ratio diverges near `2h`.
HSA4 remains exact without such a comparison.

## 4. Exponential ages give a same-prior interior outflow

For the remainder put `k_h(u)=exp(-u/h)`, with `h>0`. Write
`M_h=M_k` and `E_h=E_k`. Then

    A_k=M_h/h,
    partial_t M_h+div_x(v M_h)
       =L_q^*M_h+B-M_h/h-E_h.                       (HSA9)

This is an exact actual-law resolvent identity, not a free-flight
or additive-noise continuation. The finite terminal face satisfies

    0<=E_h(total)<=p exp(-(T-b)/h),
    M_h(I=i)=h[p_i-E_h(I=i)].                       (HSA10)

In particular `M_h(total)` is comparable to `h p` when `h` is small
relative to the fixed terminal buffer. The formula keeps the true
terminal phase, not a cemetery replacement.

Let `C_t(z,do)` be ANY one common observation channel, possibly varying
measurably with physical time. Retain `t` in the output. Linearity gives

    (A_k C)(dt,do,di)=(M_h C)(dt,do,di)/h.           (HSA11)

Consequently these two observed measures have the SAME tag posterior
on their common support. Their quadratic risk and information are
exact scalar multiples. This statement is independent of differentiating
the channel: a channel derivative or transport commutator is still
required if one passes the kinetic equation HSA9 through that channel.

Neither HSA9 nor HSA11 identifies the posterior of `B C` with the
posterior of `M_h C`. The true birth-refit square is an additional
inflow term in an entropy calculation and is not removed here.

## 5. Native risk and a common global spatial decoder

Here is a direct exponential-age version of SAD's compact-source
estimate. Assume the OPRT/OPS native hypotheses on `[0,T]`, in the form

    E sup_(t<=T)|I-B_t^phys|^2<=C D,
    int_0^T rho(t)dt + E_actual<=C D,                (HSA12)

where `rho(t)=E|I-b(t,Z_t)|^2`, `B^phys` is the canonical posterior
path version, and `E_actual` is its full actual-row receiving energy.
The common-family strip has a strict future buffer, as in OPS.

Compactify the FPC receiver by actual submarking and normalize its
receiver density in HSA2, so `|V_S|<=R_b` on `E`. The resulting
`kappa>0`, retained mass and per-tag mass bounds are tracked by the
same FPC first-source calculation. Suppose also that the incoming
source velocity is restricted to `|V_(S-)|<=R_0`.

For `R>=2(R_0+R_b+1)`, let

    g_R(t,x)=avg_(|v'|<=R) b^tr(t,x,v')dv',
    chi_R(t,x)=1_(g_R(t,x)>=1/2).                    (HSA13)

This is the SAME ordinary receiving-average decoder for birth and
occupation. The receiving trace is OPRT's trace. The domination of
each finite-ball average by the actual receiving kernel makes HSA13
well defined on every measure used below, after choosing one Borel
version on the common dominated union.

First, using the ordinary physical decoder and optimality,

    risk(M_h)<=E[1_E int_S^T e^(-(t-S)/h)
                              |I-B_t^phys|^2dt]
                 <=C h D.                          (HSA14)

This does not identify the posterior under `M_h` with the original
posterior; the original posterior is merely a permitted comparison
decoder. Including `S` in the hidden record would only improve the
optimal risk.

Second, the conditional stable maximal estimate after the bounded
stopping source gives

    P(E,|V_(S+u)|>R)<=C p u R^(-sigma),

on the part `S+u<=T`. A bound larger than one is harmless. Tonelli
and the exponential age integral imply

    int 1_(|v|>R)dM_h<=C p h^2 R^(-sigma).          (HSA15)

For an incoming state with `|v|<=R`, Jensen and the stable lower row
give the elementary receiving-average estimate

    |b(t,x,v)-g_R(t,x)|^2
       <=C R^sigma int q(t,x,v,w)
          |b^tr(t,x,v+w)-b(t,x,v)|^2nu(dw).          (HSA16)

Indeed restrict the receiver to `|v'|<=R`, so `|v'-v|<=2R`, use
the pointwise lower density there, and divide by the ball volume.
The singularity at zero only improves this lower bound.

Since `I` is a bit, `1_(chi_R!=I)<=4|g_R-I|^2`. Split through the
ordinary `b`, use HSA14's comparison estimate for the first part,
HSA6 and the actual energy for the second, and HSA15 for the velocity
tail. The result is

    int 1_(chi_R!=I)d(M_h/h)
       <=C[D+R^sigma D/h+h R^(-sigma)].             (HSA17)

At true birth, `x` is unchanged by the reset. Integrating out the
product receiver in HSA2 and applying HSA16 to the bounded incoming
velocity gives

    int 1_(chi_R!=I)dB<=C_kappa[D+R^sigma D].         (HSA18)

The first-source indicator is retained throughout; replacing it by one
in the nonnegative bounds uses the original occupation and energy,
with no event-count factor. Formula HSA18 concerns the spatial decoder,
so it does not evaluate the old posterior at the post-jump velocity.

Take `h=D^theta`, `0<theta<1/2`, and, for small `D`, choose

    R^sigma=h/sqrt(D).

The radius then eventually exceeds the fixed compact-source radii.
Equations HSA17--18 become

    error(M_h/h,chi_R)<=C sqrt(D)=o(h),
    error(B,chi_R)<=C_kappa[D+h sqrt(D)].             (HSA19)

The terminal face contributes at most `exp(-(T-b)/h)` to any bounded
decoder error. All constants are independent of the varying `h,R,D`
apart from the displayed powers and the fixed source parameters.

## 6. What has and has not been paid

The mass identities and HSA19 show that the uncopied SPATIAL information
of birth, interior outflow and terminal records agrees up to `O(sqrt D)`.
For a finite tagged measure `lambda`, use

    Info(lambda)=lambda(I=1)-risk(lambda),

and apply the exact tag mass identity HSA7 and the respective decoder
errors. No common density with respect to Lebesgue phase measure is
needed for this statement.

An entropy calculation after a new independent copy requires more:
its inflow is evaluated at the occupation's copied posterior. The
quantity `int (b_(B C)-b_(M_h C))^2 d(B C)` is not paid merely by the
uncopied information comparison. Nor can a Borel `chi_R(t,x)` be
inserted as a smooth kinetic test in HSA4 without a justified
transport/collision approximation. These are exact remaining
obligations, not hidden consequences of exponential damping.

The result keeps the original common row, the first actual source,
all physical-time supports, the finite terminal face, and the full
receiving tail. It does not replace the actual descendants by free
flight and does not assert a target theorem.

## Frozen inputs and relation to the concurrent entropy calculation

- FPC, `first_product_source_cohort_native_ledger.md`, blob
  `df7c59b45683c4dee3b570780eceb1469e283adc`: actual first source,
  birth product, mass, and original continuation.
- GCN, `galilean_coarse_noise_native_transport_identity.md`, blob
  `b5ad7ba7e6e713ba0747922c84c97f1e9ae37e78`: prebirth alive record
  and original-exit convention when that selection is used.
- OPRT, `ordinary_posterior_cadlag_receiving_trace.md`, blob
  `a9dd08ffc0b91c0c3b73cabe93f90fd544fe4547`, and OPS as cited by FPC:
  canonical physical/receiving traces and maximal native risk.
- SAD v3, `selected_actual_age_binary_spatial_decoder.md`, blob
  `e4a51c7f736f7bc47cd2fd042d2a0b1da3b7f3a9`: the compact-source
  global decoder estimate for uniform actual ages. HSA15--19 give
  the exponential-age variant directly, so no unsupported transfer
  between those age priors is used.

The receiving-trace branch is deriving the entropy identity for HSA9;
the same-prior outflow HSA11 and the distinct birth-refit obligation
are the conventions supplied for that calculation.

Version record: v1 is preserved at
`../versions/hidden_first_source_age_resolvent_and_exact_faces_v1.md`,
blob `14f73cd6bcb6f9dfef3ed070f031a0d6ec2eef09`. This revision makes
explicit that the product birth formula requires a prebirth selection
or a fixed receiver submark; the general age identity permits any
selection known at the birth.
