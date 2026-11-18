# Integrable common-bit entropy width and relative source costs

Date: 2026-11-18 UTC. Author: /root.
Identifier: **IWI28**, version 1.
Status: auxiliary deduction from checked KPF, CSP and SKR; independent
audit requested. The signed coefficient current remains unresolved.

## 1. The exact experiment and the time convention

Use KPF28's actual original law, its unchanged bit I, and k independent
conditional copies given that ONE bit. Fix an odd k>=3 independently of
alpha, the classical approximation index and the observation floor. Set
q=(k+1)/2>=2. The row, original priors and physical-time law are precisely
those in KPF. No new row or birth normalization is inferred here.

At physical time t, smooth each block by the genuine two-oblique kernel
and write P_i(t,Y;h) for the two original-color output densities. Let
P=P_0+P_1, u=P_1/P and B_k(t,h)=int P u(1-u). Put h=exp(-sigma z).
For z>=z_0 and alpha z<=c_f, KPF10 gives

    B_k(t,exp(-sigma z))<=C_k z^(-q)+C_k exp(-c_k z).       (IWI1)

All limiting classical/box errors are removed first at fixed alpha on
the whole predeclared finite floor interval, as in KPF. Statements below
are uniform on its fixed physical strip and can be integrated against
its declared finite deterministic positive time weights. If t=T-h, the
exact change of variables and enlarged-strip domination in SFF5/KPF
are retained. An arbitrary graph t(h), new stopped law or arbitrary
birth-weighted mixture is not asserted to have the KPF inputs.

## 2. Shannon entropy is integrable across logarithmic scales

Let S_k(t,h)=int P[-u log u-(1-u)log(1-u)]. The total original mass is one.
If e=min(u,1-u), then e<=2u(1-u), and binary entropy equals h_binary(e).
Concavity of h_binary and Jensen imply, with a structural harmless
adjustment when 2B exceeds 1/2,

    S_k<=C B_k log(e/B_k).                              (IWI2)

Consequently IWI1 implies

    S_k(t,exp(-sigma z))<=C_k z^(-q)log(e+z)
                                      +C_k exp(-c'_k z).

Since q>=2, the right side is integrable on [z_0,infinity). On the
fixed remaining coarse interval, S_k<=log2. Thus, uniformly in every
declared h_0=exp(-sigma Z), Z<=c_f/alpha,

    int_(h_0)^1 S_k(t,h) dh/h <= C_k.                  (IWI3)

This is a statement about the original bit, not about the sum of k
independent bits. Constants depend on the fixed k and original-law
structural data. No limit k->infinity is taken.

## 3. The monotone CSP repair costs only delta Z squared

Use one exponent 0<delta<=1/2 and ONE density ceiling

    M_den=max(1,C_k h_0^(-k Q_d)), Q_d=d(1+2/sigma),

over the complete observation interval. Let H_delta and its monotone
repair H_tilde be exactly CSP1 and CSP16. Denote
E_delta(t,h)=int H_tilde(P_0,P_1). The same fixed M_den is used for
every h. It is not refitted during an auxiliary derivative.

For r=1+delta, define f_delta(u)=[1-u^r-(1-u)^r]/delta.
Taylor's integral remainder for exp(-delta a), a>=0, gives

    0<=h_binary(u)-f_delta(u)
           <=(delta/2)[u(log u)^2+(1-u)(log(1-u))^2]
           <=C delta.                                  (IWI4)

As P^r f_delta is the normalized polarized power, CSP3 shows

    |H_tilde-P h_binary(u)|
      <=C|P^r-P|+C delta P^r+a_(delta,M_den)P.

KPF's actual positive phase moment, preserved by this stable smoother,
gives the uniform negative-entropy bound needed in CSP6. CSP7--8 and
CSP17 therefore give

    int |H_tilde-P h_binary(u)|
             <=C_k delta(1+Z) exp(C_k delta Z).          (IWI5)

In particular, for delta Z bounded, integration in dh/h yields

    0<=int_(h_0)^1 E_delta(t,h) dh/h
                    <=C_k[1+delta Z(1+Z)].              (IWI6)

For Z>=1 this is C_k(1+delta Z^2). The same estimate holds with the
physical-time weights in section 1. In particular it is uniformly
bounded when delta Z^2 is bounded, and the integrated repair vanishes
when delta Z^2 tends to zero. Uniform convergence at a single face
requires only delta Z->0; the extra Z here is explicitly paid.

## 4. Relative cell errors have no additional width multiplier

SKR28 v2 uses a lambda/2 full stable baseline and fixed nonnegative
sender cell coefficients. Its genuine full-annulus CSP source bound is

    J_q-J_qhat >=-C kappa_h^sigma A E_delta(t,h),
    A=tau+epsilon B^(2d+sigma+1)+B^(-sigma),
    kappa_h=h^(-1/sigma), B>=2.                         (IWI7)

The cells are fixed; only their whole-cell h masks change. All actual
receivers and the positive outer residual are retained. For a fixed
number of common-bit copies the errors sum over its separate mark
blocks, changing C_k only. Since kappa_h^sigma=1/h, IWI6 gives

    int dt int_(h_0)^1 [negative source bound] dh
           <=C_k A[1+delta Z^2]                         (IWI8)

for the declared finite time weights. Thus the earlier crude Z*A
estimate is unnecessary on this specific native product experiment.
IWI8 concerns the negative source error; it does not assert absolute
integrability of every separately written outer current.

## 5. A compatible dictionary with almost linear width cost

Choose L=log(e+Z), any b,c>0, and a>b(2d+sigma+1). Set

    B=L^b, epsilon=L^(-a), tau=L^(-c).

Then A in IWI7 tends to zero. An even relative-cell partition from the
smallest active radius to the largest uses at most

    N_cell<=C epsilon^(-d)
                   [1+Z+log B+|log tau|]
           <=C Z L^(ad)                                (IWI9)

cells. Indeed relative radial thickness epsilon costs epsilon^(-1)
per logarithmic radius, and angular diameter epsilon costs at most
C epsilon^(-(d-1)); opposite cells are paired. Boundary whole-shell
enlargements change only structural factors. The smallest active
radius is comparable to tau^(1/(2-sigma)) h_0^(1/sigma).

The positive one-hot mark features have norm at most sqrt(2), and
their fixed sender vector has squared norm at most C(1+N_cell).
For fixed k the product factor radius consequently satisfies

    R_(H,k)^2 <= C_k Z L^(ad).                           (IWI10)

It is a valid fixed dictionary on the entire declared h interval.
The old unconditional polynomial-rank estimates remain true; IWI10
is a sharper bound using the new relative source and this native
integrated-entropy input.

A concrete compatible exponent choice is delta=Z^(-ell), where

    ell>max(2,1+1/sigma).

For sufficiently large Z this gives delta Z^2->0, the safe PEA/RQP
condition delta<=c(R_(H,k)^2)^(-(1+1/sigma)), and the CAC shared Euler
defect condition

    delta Z tau^(-sigma/(2-sigma))->0.

The PEA density cap delta<=1/(2kQ_d) also holds eventually. Every
parameter is fixed before classical errors are removed. KPF permits
a sufficiently large FIXED k to pay any already specified polynomial
fine-face cost. Such a cost must be stated before choosing k; this
sentence does not manufacture a missing signed-potential estimate.

## 6. Exact remaining obligation

The conclusion is summable original-law approximation error and a
smaller factor-radius cost. It is not a proof of the binary physical
current. CAC's coefficient-bit covariance current, all kinetic/copy/
time terms and any actual signed-potential faces still need a valid
joint estimate. A finite bound on an adverse integrated current is
not by itself the required small bound relative to a positive coarse
face. No unrestricted Holder conclusion is claimed.

Sources used at their checked versions:
- KPF28 v1: ce168742b3c4957b4f800b1abd6619c019708412.
- CSP28 v2: 63c7990674ab58bf8a66cecf64aeb09c3c618a56.
- SKR28 v2: d6d1362764f835a282ded962c6af64925e17fe31.
- CAC28 v1: 9a0eec6bfb74193c7f775e928a6df3f89bf89950.

Fixed project deadline: 2026-11-18 04:39:15 UTC.
