# Same-mark coefficient energy is not absorbed by triangular density dissipation

Date: 2026-11-19 UTC. Author: `/root/alternative`.
Identifier: **SDC32**, version 1.
Status: written auxiliary countercalibration; independent audit requested.
It tests a generic frozen-prior absorption step, not a native signed current
or the target regularity theorem.

## 1. The exact question answered

TAF32 has the genuine positive identity

    C_h=A_h+(m/h)M_h

for its triangular-power observer. Its scalar power inequality leaves the
physical same-mark coefficient square E_diag in TAF26. This note proves
that, for one fixed admissible row and one fixed smooth probability prior,
that square has a logarithmically divergent auxiliary-age integral while
all three positive scalar density dissipations stay bounded at small ages.
Consequently a generic absorption by those density terms is false. The
signed physical current can have cancellations discarded by E_diag.

Exact source bytes inspected:

- TAF32 version 1, `receiving_triangular_stable_auxiliary_flow.md`,
  blob `88b7ad126f2be716c60122ff614419979e816454`.
- MEB32 version 1, `alternative_mark_entry_faces_and_fixed_row_calibration.md`,
  blob `6d96b79360382abc8ca3b89eda3199a88d09fa51`.

The frozen TAF32 audit is
`../audits/alternative_audit_triangular_stable_auxiliary_flow.md`,
blob `f7a2ff384254a0f0475d4c94d696d9bc7307c863`.

## 2. A single fixed row and probability prior

Fix d=1, `0<sigma<2`, `0<lambda<Lambda`, an integer m>=1,
`0<a<lambda`, and `1<gamma<=3/2`. Use the exact TAF32 observer

    M_h=a int_(-h)^0 (1+u/h)^m (D_u)_*nu du,
    nu(dw)=|w|^(-1-sigma)dw,       D_u w=(u w,w).

Write K_h for its probability convolution. If
`psi(eta)=c_(1,sigma)|eta|^sigma`, its velocity-character multiplier is

    Khat_h(0,eta)=exp[-theta h |eta|^sigma],
    theta=a c_(1,sigma)/(m+1)>0.                         (SDC1)

Let `r_n=2^(-n)`, `k_n=2^n`, and
`A_n={r_n/2<|w|<=r_n}`. Put

    a0=(lambda+Lambda)/2,       kappa=(Lambda-lambda)/4,
    k(v,w)=a0+kappa e_n(w)cos(k_n v),    w in A_n,
    k(v,w)=a0                         otherwise,       (SDC2)

where every e_n is even and takes values in {-1,1}. Either e_n=1 or the
stationary cancellation choice of MEB32 may be used. This is one fixed
bounded, positive, increment-even full row, independent of h.

Fix a normalized Gaussian probability density F on R^2. Set

    f_h=F*K_h,
    Q_(h,w)=[F(k(.,w)-a)]*K_h,
    b_(h,w)=Q_(h,w)/f_h in [lambda-a,Lambda-a].          (SDC3)

This is an ordinary Euclidean observation with a finite probability prior.
In particular f_h is not a uniform density on an infinite phase space.

## 3. The actual same-mark square at a matched scale

For every fixed w define

    J_w(h)=int min(f_h(z),f_h(z+D_0 w))^gamma
          |b_(h,w)(z+D_0 w)-b_(h,w)(z)|^2 dz.           (SDC4)

Thus `E_diag(h)=int J_w(h)nu(dw)` is exactly TAF26. For
`h=tau r_n^sigma`, `w in A_n`, and `vmark=k_n w`, the asymptotic is

    J_w(tau r_n^sigma)
       =kappa^2 exp(-2theta tau) M_gamma
                                (1-cos(vmark))+o(1),  (SDC5)
    M_gamma=int F^gamma>0.

The error is uniform for tau in a fixed compact subset of `(0,infinity)`,
for `1/2<=|vmark|<=1`, and for the two choices of e_n(w).

To prove this, repeat the oscillatory convolution argument of MEB32 with
the multiplier (SDC1). At matching scales,

    f_h ->F in L^gamma,
    (F cos(k_n v))*K_h
          -exp(-theta tau)F cos(k_n v) ->0 in L^gamma.  (SDC6)

The error is uniformly bounded by
`int ||F(.-z)-F||_gamma K_h(dz)`, which tends to zero as the observer
concentrates. Translating by `D_0 w`, with `|w|<=r_n`, gives the same
statements, with the phase of the cosine shifted by vmark. The translated
F may be replaced by F using L^gamma translation continuity.

Passing to the quotient in (SDC4) is justified without a density lower
bound. On the product coefficient cone

    r,s>=0,       l r<=q<=L r,       l s<=Q<=L s,

the function

    H(r,q,s,Q)=min(r,s)^gamma (q/r-Q/s)^2              (SDC7)

extends continuously by zero if r=0 or s=0. In either region r<=s or
s<=r, its first derivatives are bounded by
`C_(gamma,L)(r+s)^(gamma-1)`. For example, in r<=s the derivative in Q
is at most `C r^gamma/s<=C r^(gamma-1)`, and the derivative in q is at
most `C r^(gamma-1)`. Derivatives in r,s obey the same bound because the
two coefficient ratios stay bounded. The possible corner at r=s is
handled by splitting a segment there. Holder's inequality then proves L1
continuity under L^gamma convergence of all four arguments on this cone.

Apply this continuity to (SDC6) and its translate. The limiting integrand
is

    kappa^2 exp(-2theta tau) F(z)^gamma
          [cos(k_n v+vmark)-cos(k_n v)]^2.

Riemann--Lebesgue applied to F^gamma gives (SDC5); the limiting mean of the
squared trigonometric difference is exactly `1-cos(vmark)`. Uniformity
in vmark follows from the explicit finite trigonometric expansion.

## 4. Logarithmic divergence of the age integral

Let `h_n=r_n^sigma` and `I_n=[h_n,2^(sigma/2)h_n]`. These intervals are
disjoint. Since `1-cos(vmark)>=1-cos(1/2)>0`, equation (SDC5) gives a
constant c0>0 such that for every sufficiently large n,

    J_w(h)>=c0,       h in I_n, w in A_n.               (SDC8)

The full stable mass of this annulus is

    nu(A_n)={2(2^sigma-1)/sigma}r_n^(-sigma).

Consequently

    E_diag(h)>=c1/h,        h in I_n,                 (SDC9)

and for every fixed R>0,

    int_epsilon^R E_diag(h)dh
          >=c2 log(1/epsilon)-C_R ->infinity.          (SDC10)

No choice of a nonzero fixed factor gamma-1 makes this integral finite.
This concerns the actual coefficient square, not only an upper bound
obtained from the reverse score estimate.

## 5. The competing scalar density dissipations stay bounded

For scalar `Phi(r)=r^gamma`, define D as in TAF13. If r,s>=0 and
`1<gamma<2`, the arithmetic-geometric mean inequality gives

    (r-s)(r^(gamma-1)-s^(gamma-1))
       <=(r^(gamma/2)-s^(gamma/2))^2.                  (SDC11)

Indeed, after cancelling r^gamma+s^gamma, this is just
`r s^(gamma-1)+r^(gamma-1)s>=2(rs)^(gamma/2)`.

Put `g_h=f_h^(gamma/2)`. Convexity of
`(r,q)->|q|^2 r^(gamma-2)` for r>0, together with convolution Jensen,
implies

    ||g_h||_2^2<=M_gamma,
    ||grad g_h||_2^2
      <=(gamma^2/4)int F^(gamma-2)|grad F|^2=:J_gamma<infinity.
                                                               (SDC12)

The gradient formula uses `grad f_h=(grad F)*K_h`; there is no rough
coefficient derivative. The convexity holds for any vector q, so no sign
condition on grad F is needed. Gaussian F has the displayed finite energy.

For any `|u|<=R`, (SDC11), (SDC12), and the elementary translation bound
in H1 give

    D_((D_u)_*nu)[f_h]
       <=(gamma/2)int ||g_h(.-D_u w)-g_h||_2^2 nu(dw)
       <=C_(gamma,sigma,R)(J_gamma+M_gamma),            (SDC13)

uniformly in h. Here small marks use
`||Delta_(D_u w)g_h||_2^2<=|D_u w|^2||grad g_h||_2^2`,
and marks larger than one use `4||g_h||_2^2`. Both stable integrals
are finite because `0<sigma<2`.

The total scalar slope weights are

    int M_h =a h/(m+1),
    int A_h =a/(m+1),
    int C_h =a,                                         (SDC14)

where these mean the masses of their measures on the slope parameter,
not the infinite total masses of their phase Levy measures. Equations
(SDC13)--(SDC14) imply, uniformly for `0<h<=R`,

    D_(nu0)[f_h]+D_(A_h)[f_h]+h^(-1)D_(M_h)[f_h]
                          +D_(C_h)[f_h] <=C_R<infinity. (SDC15)

Their auxiliary-age integrals are therefore finite, in contrast to
(SDC10). This also excludes a pointwise homogeneous absorption of E_diag
by these scalar density dissipations with any fixed finite constant.

## 6. Positive-age finiteness of the coefficient square

For completeness, the example can be read with finite E_diag at every
fixed h>0. The following standard Gaussian-mixture argument supplies the
needed elementary fact for this particular observer.

The exponent `|eta+u xi|^sigma` is obtained by subordinating a Gaussian
with a positive sigma/2-stable subordinator. Equivalently K_h is a mixture
of centered Gaussian laws with covariance

    Q=2 int_(-h)^0 D_u D_u^T dS(u),                    (SDC16)

where S is a positive independently scattered sigma/2-stable random
measure with control density `a c_(1,sigma)(1+u/h)^m du`; harmless
normalization constants can be absorbed in S. Its Laplace functional
verifies (SDC16) directly from TAF3.

Choose two separated closed slope subintervals strictly inside (-h,0),
with positive lengths, and let S1,S2 be their masses. Each is a positive
nondegenerate sigma/2-stable variable. For every phase frequency zeta,
the sum of the squared projections onto D_u from any one point of each
subinterval is bounded below by `c_h|zeta|^2`. Thus

    Q>=c_h min(S1,S2) Id.

All negative moments of each S_j are finite: for example
`E[1/S_j]=int_0^infinity exp(-c_j t^(sigma/2))dt<infinity`.
Conditional Gaussian Fisher information and Jensen therefore give

    int |grad K_h|^2/K_h <=E tr(Q^(-1))<infinity.       (SDC17)

One can equivalently obtain the inequality first for regularized Gaussian
mixtures and pass by lower semicontinuity. The smooth density of K_h
identifies the result with its ordinary gradient.

For a general bounded latent coefficient c, let b and b' be its observed
conditional means at z and z+D_0w, and let f,f' be the corresponding
densities. Normalize the two square-root likelihood vectors in L2(F).
Cauchy--Schwarz gives

    min(f,f') |b-b'|^2
       <=4||c||_infinity^2 int F(y)
          |sqrt(K_h(z-y))-sqrt(K_h(z+D_0w-y))|^2dy.     (SDC18)

Indeed the coefficient difference is at most twice its bound times the
distance of the normalized likelihood vectors, and that distance squared
times the smaller squared norm is at most the unnormalized distance
squared. Since `f_h<=||F||_infinity`, integration in z and (SDC17) bound
J_w(h) by `C_h min(|w|^2,1)`, uniformly in the latent coefficient within
the same bounds. This proves `E_diag(h)<infinity` for every h>0. Its failure
is exactly at the age summation, not at the definition at a positive age.

## 7. What remains possible

The prior in this note is frozen; it is not asserted to satisfy the
physical equation with a zero or small source for the row (SDC2).
Consequently the example does not contradict TAF27, which retains both
the signed physical current and the actual source. It does not provide
complementary native profiles or refute any target exponent.

It identifies a necessary change in a prospective proof: one must exploit
the complete physical signed current, actual compatible native fields, or
a paid source relation before replacing the current by the generic
same-mark square. Own-observer amplitude dissipation is a valid new budget,
but it cannot alone absorb that square on arbitrary frozen inputs.
