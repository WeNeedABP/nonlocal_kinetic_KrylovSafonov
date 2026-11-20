# Actual receiver dilution makes the spatially separated mirror history lower order

Date: 20 November 2026. Author: `/root/kinetic_mollification`.
Identifier: **RCG34**, version 1.
Status: complete receiver-core mirror estimate with exact positive-tail
allowances. Independent audit requested. Native spatial/source purification
and the full receiving-tail passage remain open.

## 1. Exact sources and intended improvement

Complete sources read:

- actual stationary reversible SDR construction,
  `research/2026-10-30-second-window/bridge_actual_stein_dilation_realization.md`,
  blob `ac1cefd71bb9853b1f6ff6b42abe658a1bc4a9b4`;
- reverse endpoint concentration RSC34,
  `duality_reverse_stein_endpoint_concentration.md`,
  blob `0944bb2e065fb091e634f7746d395871bbfa8c9e`;
- exact mirror Schur estimate MSG34,
  `mollification_mirror_schur_two_mark_geometry.md`,
  blob `616a33b81a313985455bd5f4588a0ac6f3de2456`;
- actual arithmetic-height endpoint Jensen/classifier,
  `duality_height_bridge_endpoint_classifier.md`,
  blob `3a8436597b34cf9fcb7d5f9f0f3dd2e298701c33`.

MSG34's critical mirror branch requires one broad future mark and broad
CURRENT remaining variance. The actual bounded RECEIVER population has
an extra inverse power of the original current Q. Retaining that factor
before Palm integration makes this branch strictly smaller. RSC34 removes
the apparent need to bound the intermediate Stein velocity.

## 2. Original marks, endpoints and the reversible conditional estimate

Use a=sigma/2 in (0,1). Q denotes the original exogenous stable clock
mark, eta=Qs its operational variance amount, and q=Q-eta=Q(1-s).
The transported physical row variance theta satisfies
`c_-Q<=theta<=c_+Q`. The original SDR bridge is

    W_s=sqrt(theta s) Z_(log s),

where Z is the exact stationary reversible OU martingale-problem law.
The effective original bracket matrix in the Q-clock convention includes
theta/Q. The original physical receiver remains v_post=v_pre+W_1.

For clarity the essential RSC argument is reconstructed here. Time
reversibility makes R_u=Z_(-u) solve the same OU martingale problem in
its reversed natural forward filtration. Thus

    dR_u=-(1/2)R_u du+dN_u,       d<N>_u<=L I du,
    W_s-sW_1=sqrt(theta)s int_0^(log(1/s))exp(u/2)dN_u. (C1)

Conditional on the initial endpoint R_0, the right side has bracket
at most L theta s(1-s)I. The conditional exponential martingale bound
therefore gives the subGaussian mgf in RSC5. This is an UPPER bound in
the reverse conditioning direction; it neither assumes nor proves a
Markov transition density given the entire forward Stein history.

The statement is valid at the actual endpoints covered by SDR's
parameter/endpoint disintegration. Conditioning on a physical receiver
here is an analysis of that existing joint law, not a change of its
physical source compensator.

## 3. Split the projected noise into future and mixed parts

For the strictly future original clock on lag (0,r], put

    S_j=int_0^r u^j dS_u,
    K=S2-S1^2/S0,
    c0=S0-S1^2/S2,
    D_q=S2-S1^2/(S0+q),      beta_q=S1/(S0+q).          (C2)

The unsheared Gaussian observation has actual covariance
`2b [[S2,-S1],[-S1,S0+q]] tensor I_d`. After the output shear
`y_x -> y_x+beta_q y_v`, its spatial coordinate is exactly

    x+beta_q[(1-s)v_pre+s v_post]
       +beta_q(W_s-sW_1)+G_(2bD_q).                    (C3)

There is a sharper identity than just bounding the middle term by D_q:

    beta_q^2 Qs(1-s)
      =s[S0/(S0+q)](D_q-K)<=D_q-K.                    (C4)

Thus the actual reverse bridge noise occurs only in the MIXED part.
In distribution the independent projected Gaussian can be split into
independent pieces of covariances 2bK and 2b(D_q-K). Combine the second
with the bridge residual. Conditional on the actual endpoint, the two
resulting spatial errors have respectively Gaussian/subGaussian scales

    2bK,             C_b(D_q-K),
    C_b=C_*(1+b),                                      (C5)

with a structural C_* including theta/Q and SDR ellipticity. In particular
the bridge noise is NOT multiplied by b. This factor distinction will
remain visible in the final bound.

## 4. Spatially separated physical cores and genuine endpoint masses

Let the original incoming carrier have conditional mass at most M.
For colour i retain a positive ENDPOINT subpopulation on which

    x in X_i,        |v_pre|<=V_pre,       |v_post|<=V_rec,
    dist(X_0,X_1)>=delta_x,
    2r max(V_pre,V_rec)<=delta_x/2.                     (C6)

The heights are the actual current-time receiving heights, and their
features satisfy 0<=F_i<=1. No intermediate velocity bound is imposed.
For these endpoint populations the means in C3 are separated by at least
delta_x/2. A common nearest-set classifier, C1--C5, and output Cauchy give,
on each fixed clock/current-Q/current-fraction fibre,

    E_good(Q,s)
      <=C_d sqrt(M0_good(Q)M1_good(Q))
          {exp[-c delta_x^2/(bK)]
              +exp[-c delta_x^2/(C_b(D_q-K))]}.         (C7)

Zero variances use exp(-infinity)=0. Cauchy is performed conditionally
BEFORE the stable-clock average; no square root of an already averaged
rare-clock probability is introduced.

The original endpoint law is a bounded Gaussian tilt with variance
theta comparable to Q. Therefore, uniformly in the actual incoming row,

    M_i_good(Q)<=C M m_V(Q),
    m_V(Q)=min(1,V_rec^d Q^(-d/2)).                     (C8)

The feature and any retained core event only decrease this mass. This
bound is independent of s because the endpoint is the SAME original
receiver throughout its attached bridge.

## 5. The exact endpoint-diluted Palm weight

Keep C8 inside the original complete-current integral. Changing variables
from (Q,eta) to (Q,q=Q-eta) gives the positive scalar weight

    w_V(q)=c_a int_q^infinity Q^(-1-a)m_V(Q)dQ
      <=C_(a,d) q^(-a)min(1,V_rec^d q^(-d/2)).          (C9)

This identity does not assume the actual source populations are independent
of Q. Their uniform endpoint-density upper bound was used first. It also
does not replace a posterior-weighted source by an unconditional budget.
The score multiplier is still exactly `1/[2b(q+c0)]`.

For comparison, imposing only an intermediate velocity core gives the
weaker bound `w(q)<=C q^(-a)min(1,(V^2/q)^beta)` for any
0<beta<min(d/2,1), using SDR's time-s dilation marginal. The receiver
bound C9 gains the FULL exponent d/2 and needs no intermediate tail.

## 6. Integrating the two geometrically distinct noise terms

The future-only branch uses the beta integral and c0>=K/r^2:

    E[1_(K>h)int_0^infinity w_V(q)/(q+c0)dq]
      <=C r^2(r^2/h)^(3a).                             (C10)

Indeed w_V<=C q^(-a), so the integral is at most C c0^(-a), and
MSG34's trimmed-clock Schur tail supplies the remaining two-mark factor.

For the mixed branch,

    D_q-K<=r^2 min(q,S0).

Thus if D_q-K>h, then q>h/r^2 and S0>h/r^2. The original stable
tail and C9 give

    E int_0^infinity w_V(q)/(q+c0)1_(D_q-K>h)dq
      <=C r V_rec^d(r^2/h)^(2a+d/2).                   (C11)

Both estimates hold for all h>0, without a full clock first moment.
Their right sides can be capped by the total mirror mass C/r if useful.

Apply layer cake to the two exponentials in C7. The resulting GOOD
receiver mirror history is

    H_good(r):=E_future int nu_a(dQ)int_0^Q
                    kappa_(Q-eta) E_good(Q,eta/Q)deta

      <=C M [ b^(3a-1)r^(2+6a)delta_x^(-6a)
          +b^(-1)C_b^(2a+d/2)V_rec^d
                     r^(1+4a+d)delta_x^(-4a-d) ].      (C12)

For fixed structural b, fixed physical cores and fixed spatial separation,
these are respectively the powers

    r^(2+3sigma),            r^(1+2sigma+d).            (C13)

Both are strictly smaller as r->0 than the undiluted critical certificate
r^(1+2sigma). After ordinary age and physical-time rectangle integration,
the same extra factors persist. C12 is an ACTUAL receiver-core history
estimate; it does not compare unnormalized constants of a different
coarse law or let V_rec grow with r without retaining its displayed cost.

## 7. Arithmetic bridge population and full true receiver tails

For the actual arithmetic-height bridge, conditional Jensen gives the
positive measure domination

    n_i^bridge<=n_i^endpoint,

where the latter weights F_i at the ORIGINAL physical receiver but uses
the actual intermediate W_s and same observation. Therefore its Hellinger
overlap is bounded by the endpoint overlap to which C7 applies.

Split the endpoint prior into the good core in C6 and its actual positive
bad mass. The exact general allowance is

    H(endpoint full)<=H(good)
       +sqrt(M0_bad M1_full)+sqrt(M1_bad M0_full).        (C14)

Consequently the full original arithmetic-height history is bounded by
C12 PLUS the literal mirror integral of the two terms in C14. This term
includes every omitted receiver velocity, spatial box, wrong-height set
or source-core exclusion. There is no discarded tail and no physical
velocity truncation of the operator. A constant small bad mass alone
would still pay a multiple of dr/r; decay or actual source payment is
needed before removing the fine floor.

For a source-paid alternative the useful algebraic inequality is

    e_full-e_good
       <=e_full(n0_bad/n0_full+n1_bad/n1_full)
        =2 sum_i T_i(full)n_i_bad,                     (C15)

which follows from `1-sqrt((1-x)(1-y))<=x+y` for x,y in [0,1]. Thus a
POINTWISE same-output domination of n_i_bad by an actual positive source
would pay its overlap LINEARLY by the tested source. Such a domination
is a separate native receiving/source statement, not supplied by C8 or
by an unweighted source budget. No source is charged a second time here.

## 8. What is left

The intermediate Stein-velocity tail is now removed rigorously by reverse
endpoint concentration. The good physical receiver population produces
a new lower-order mixed-clock history through its original Gaussian-tilt
mass. Remaining obligations are:

1. split native low-height populations into genuinely spatially separated
   physical cores and source-paid velocity-near/one-rank exceptions;
2. control the C14 or C15 allowance on the SAME original source/output
   carrier, including true exits and full exterior values;
3. choose core sizes, separation and lag together with the actual coarse
   component, keeping all constants and the ordered native limits.

In particular it would be invalid to use an extremely large V_rec to
make an exit probability tiny and then drop V_rec^d from C12. The result
closes a substantive geometric/source-law interface, not the full target.
