# A weighted nonstable observer with a paid own-amplitude reserve

Date: 2026-11-19 UTC. Author: `/root/alternative`.
Identifier: **WNC32**, version 1.
Status: auxiliary extension of NQF32 and HLS32; independent audit
requested. No arbitrary-row native covariance estimate is asserted.

## 1. Definition and complete statement

Fix d>=1, 0<sigma<2, m>0, and kappa>1. With the notation of NQF32,
define

    M_h^(a,c,m)(de)
      =a int_0^h (s/h)^m int 1{|w|<=c s^(1/sigma)}
                       delta_(D_(s-h)w)(de)nu(dw)ds.             (WNC1)

Let K_h^(a,c,m) be its centered symmetric infinitely divisible law.
For finite L>1 and T_0, depending on d,sigma,m,kappa, if

    a c^(-sigma)>=T_0,

then for every h>0

    K_(Lh)^(a,c,m)=K_h^(kappa a,c,m)*J_h                         (WNC2)

for a strictly positive smooth probability density J_h. The factor is
not infinitely divisible. The observer has ordinary kinetic scaling,
not an h^epsilon change of amplitude. Write C_h for the POSITIVE
slope-derivative generator and B_h=L_(b_h) for the vertical endpoint
generator. Its full physical commutator and age difference are exactly

    [T,K_h]=(C_h-B_h)K_h,    C_h-A_h=(m/h)L_(M_h),
    b_h(w)=a 1{|w|<=c h^(1/sigma)}.                              (WNC3)

Consequently the same original lower row pays b_h if a<ell and leaves
the FAVORABLE own-amplitude dissipation (m/h)D_(M_h). All constants
may depend on m. Taking m large does not give a free large coercivity
constant; Section 4 records the changing shape explicitly.

Exact dependencies are NQF32,
`alternative_nonstable_causal_exact_convolution_factor.md`, blob
`25eef00f7e38a093d58ed686a7d24bec6afdd986`, and HLS32,
`alternative_hardcap_logarithmic_relative_derivatives.md`, blob
`45888cc3a772c172f21c440acb256128158c01d1`. The proof below verifies
every hypothesis of their factor and score arguments for the changed
measure; it does not simply assume shape stability.

## 2. The two positive generators and their exact difference

Put s=h+u and, at each fixed w!=0, put s_w=(|w|/c)^sigma. The slope
weight in (WNC1) is

    ell(h,u,w)=a (s/h)^m 1{s>=s_w},    -h<u<0.

Its weak derivative in h at fixed u is

    partial_h ell
      =(a m/h)(s/h)^(m-1)(1-s/h)1{s>=s_w}
           +a(s/h)^m delta_(s_w)(s).                            (WNC4)

Both terms are nonnegative. The vanishing birth endpoint at s=0
produces no extra boundary term for w!=0. This proves A_h>=0.
The positive generator C_h has slope distribution partial_u ell, namely

    partial_u ell
      =(a m/h)(s/h)^(m-1)1{s>=s_w}
           +a(s/h)^m delta_(s_w)(s).

The endpoint at u=0 subtracts exactly B_h, with Levy measure b_h(w)nu
on the vertical plane. Subtracting (WNC4) from the positive slope
derivative gives (m/h)ell, proving both statements in (WNC3) with
every boundary term retained. The convention is the same
as the independently audited TSA v2 and NQF32 commutator.

All displayed positive measures satisfy Levy integrability. Near
s=0, their second-moment-weighted integrands have powers bounded by
a constant times s^(m+2/sigma-2)ds; this is integrable because
m+2/sigma>1. At fixed h their jumps are bounded. The identities are
valid as weak Levy-measure identities before any density calculation.

## 3. Exact factor proof and logarithmic scores survive the change

Let mu_h^m=M_h^(1,1,m), with characteristic exponent F_h^m. The changes
of variables in NQF32 give exactly

    F_h^m(k)=F_1^m(S_h^T k),
    exponent(K_h^(a,c,m))=a c^(-sigma)F_h^m(c k).                (WNC5)

The proof of NQF9 is unchanged on any fixed slope interval strictly
inside (-1,0), since (1+u)^m is then bounded above and below by
positive constants. Thus

    F_1^m(k) comparable_(d,sigma,m) min(|k|^2,|k|^sigma),
    F_L^m(k)>=c_(d,sigma,m)L F_1^m(k).                           (WNC6)

For the extra exponential-tilt term, the shared fine and coarse slope
weights have ratio

    [(1+u/L)/(1+u)]^m>=1,    -1<u<0.                            (WNC7)

Their mark-cap ratio is still at least L^(1/sigma). Therefore the
radial monotone-weight proof NQF11--14 gives

    E_L^m(theta,k)>=gamma_sigma L^((2-sigma)/sigma)
                                               E_1^m(theta,k).

Choose L large enough that both this multiplier and that in (WNC6)
are at least 2 kappa. It follows exactly as before that

    G_L^m(theta,k)-kappa G_1^m(theta,k)>=G_L^m(theta,k)/2         (WNC8)

for every real theta,k. The changed measures still have bounded
jumps. Every exposed packet in NQF32 may be chosen inside a slope
interval where (s/L)^m has a positive lower bound. Its positive
projection, full-span second moment, nonlattice Fourier decay and
finite spherical cover therefore persist, with m-dependent constants.

Equations (WNC6)--(WNC8) supply all ingredients of NQF32's uniform
saddlepoint proof: H>=H_+/2>=m_0 Id, the absolute signed second moment
is at most 3H, centered Taylor errors are uniform, and remote Fourier
tails are exponentially small in the real tilt. That proof gives
positivity for all t=a c^(-sigma)>=T_0 and hence (WNC2). Near u=0 and
w=0 the shared slope-weight ratio tends to one. Since kappa>1, the
formal difference mu_L^m-kappa mu_1^m is negative on an actual
small-mark slope annulus sufficiently close to u=0. Uniqueness of
the Levy representation therefore again makes J_h non-ID.

HLS32's relative-derivative proof uses exactly the same Fourier
moments and exposed packets. It applies both to the weighted positive
observer and its non-ID factor. In particular the observer and its
half-amplitude kernel have ordinary kinetic derivative powers and
only logarithmic growth in normalized output coordinates. Their
normalized noise scores have the same double-exponential tail on
every fixed structural amplitude interval. The half-amplitude
identity K_h^a=K_h^(a/2)*K_h^(a/2) remains exact.

## 4. The m dependence is material

Let p=m+2/sigma and

    c_(d,sigma)=|S^(d-1)|/[d(2-sigma)].

Direct integration of the bounded-jump covariance gives

    Cov(V)=a c^(2-sigma)c_(d,sigma) h^(2/sigma) Id/p,

    Cov(X,V)=-a c^(2-sigma)c_(d,sigma)
                          h^(1+2/sigma) Id/[p(p+1)],

    Cov(X)=2a c^(2-sigma)c_(d,sigma)
                      h^(2+2/sigma) Id/[p(p+1)(p+2)].           (WNC9)

For example these are the elementary beta integrals of
s^(p-1), (h-s)s^(p-1), and (h-s)^2s^(p-1). The normalized phase
covariance is positive definite. Its velocity width shrinks like
m^(-1/2) and its spatial width like m^(-3/2) for large m, with a,c
fixed. Thus there is no m-uniform shape or score theorem here.

There is an equally direct energy check. At constant reference density,
for a bounded smooth feature depending only on v, the own-amplitude
energy obeys

    (m/h)D_(M_h) <= [a m/(m+1)] E_vertical,                     (WNC10)

where E_vertical is its full stable velocity energy. Indeed discard
the mark cap, use that the feature ignores the slope displacement,
and integrate (s/h)^m ds/h=1/(m+1). In particular the visible factor
m in (WNC3) does not provide unlimited vertical absorption.

## 5. The resulting native identity and remaining obligation

Use the same native law, live label and notation as NBC32 and NBR32.
Set r_w=K_h*((k_w-b_h(w))mu)/P, and keep the ORIGINAL covariance
e_w=Cov(k_w,F|output). The exact weighted-observer identities are

    partial_t R=D_(A_h)+(m/h)D_(M_h)+D_r+C_cov+N_live,
    partial_h R=D_(A_h),

    (partial_t-partial_h)R
          =(m/h)D_(M_h)+D_r+C_cov+N_live.                       (WNC11)

NBC32's native source absorption is unchanged because
`k/(k-b_h)<=ell/(ell-a)`. Its honest exit, complete receiving-mark
and cutoff-current conventions remain necessary. The feature e_w
does not acquire an age derivative from subtracting the deterministic
row b_h.

This gives the same favorable own-amplitude position in the directed
ledger as TAF32, while retaining NQF32's ordinary kinetic scaling and
exact probability amplification. The generic coefficient-only entry
calibration in NBR32 still transfers: its attenuation is obtained by
replacing F_1 with F_1^m, which remains strictly positive on every
nonzero fixed frequency. Therefore the term C_cov in (WNC11) must
still be treated with the actual native label and source information;
an infinite sum of coefficient-only feature drops has not been paid.
