# A finite-box branch Poincare estimate for the exact product-fiber law

Date: 2026-11-15 UTC. Author: /root/independent_route.
Abbreviation: **BFP**, version 1.
Status: complete quantitative auxiliary candidate; independent audit requested.
This is a stability estimate for OPF's SAME RVP representation. It does not
construct that representation for the native failure family and does not
resolve the unrestricted classical Holder target.

The key quantitative improvement over the exact sliding-overlap proof is
to use outgoing edges on lower half-cells and incoming edges on upper
half-cells. Every point in either half then sees the ENTIRE time-shift
interval. The resulting finite-box constants have polynomial growth in
the velocity cutoff for Student receivers.

## 1. Exact statement and inherited experiment

Use OPF2's fixed strip J=(t_0,t_1), births s in [s_-,s_+], period P>0,
terminal T, h(t)=T-t, and h_s=T-s. In particular

    delta <= t-s <= h(t)/2,      t in J,
    0<h_min<=h(t)<=h_max<infinity.

Retain the exact independent initial-velocity coordinate of RVP:

    X_t(v)=B_t+P K(v)-h(t)v,
    K(v)=-floor((U-h_s v)/P),        0<=U<P.              (BFP1)

For this assertion B_t can be ANY measurable function of t. Thus all
constants below are independent of the inherited path Y after conditioning
on (s,Y). No bounded-path event is used in the branch estimate itself.

Let r be a bounded probability density with

    r_R:=inf_{|v|<=R}r(v)>0 for every finite R.             (BFP2)

For every R>=1 there exist finite R'=R'(R)>=R and C_R, depending only
on the fixed strip, P and r on [-R',R'], such that the following holds.
For every measurable F:R->[0,1] and measurable Theta:J x R->R,
there is a measurable c=c(s,U,F) in [0,1] with

    integral_{|v|<=R} |F(v)-c|^2 r(v)dv
       <= C_R integral_J integral_{|v|<=R'}
              |F(v)-Theta(t,X_t(v))|^2 r(v)dv dt.         (BFP3)

The constant c is an explicit mean, defined in BFP13 below. If F depends
measurably on (s,Y), c does also. The observation and all receiving
velocities on the right belong to a finite larger velocity box.

For a Student-type receiver satisfying

    c_r(1+|v|)^(-1-m) <= r(v)
                         <= C_r(1+|v|)^(-1-m),   m>0,    (BFP4)

one can take R'<=C(1+R) and

    C_R <= C(1+R)^(m+4),                                (BFP5)

with C depending on the stated fixed data and m,c_r,C_r. No optimization
of this polynomial exponent is intended.

## 2. A quantitative measurable translation lemma

Let A be an interval of length L>0 and Q an interval of length w>0.
For measurable f with finite quantities below write

    E=integral_A integral_Q |f(z+q)-f(z)|^2 dq dz,
    D=integral_{A x A, |z-z'|<w/2}|f(z)-f(z')|^2 dz dz'.

The intersection (z+Q) intersect (z'+Q) has length at least w/2 in
the domain of D. Insert its points as a third vertex in the squared
triangle inequality. For each fixed (z,y) the remaining allowed z'
have total length at most w. Fubini therefore gives

    (w/2)D <= 4w E,       hence D<=8E.                   (BFP6)

Partition A into N equal intervals, where N=ceil(4L/w), increased to
one if necessary. Their length ell=L/N satisfies 2ell<=w/2 when N>1;
if N=1, the same assertion follows from w>=4L. All within-cell and
adjacent-cell pairs are consequently counted by D. Denote the means
on those cells by m_j. The within-cell variance identity and

    sum_j |m_j-average_i m_i|^2
                 <= (N^2/2) sum_{j<N}|m_{j+1}-m_j|^2

(a deliberately loose finite-chain estimate) give

    integral_A |f-average_A f|^2 <= (N^3/L)D
                                      <= (8N^3/L)E.      (BFP7)

For the half-cells below L=1/2 and w<=1/2. With

    N_w=ceil(2/w),      K_w=16 N_w^3,

the constant in BFP7 is K_w. This proof is entirely measurable and
does not differentiate f.

## 3. Normalized exact common-output edges

Put

    D_s=P/h_s,       b_s=U/h_s,
    z=(v-b_s)/D_s,
    u(t)=(t-s)/h(t),
    a_s=u(t_0),      b_s^time=u(t_1),
    w_s=b_s^time-a_s.                                   (BFP8)

To avoid confusing the velocity translation b_s with the time endpoint,
write a=a_s and b=b_s^time for the rest of the normalized proof. Then

    0<a<b<=1/2,       w=b-a>0,
    q(t)/D_s=P/[h(t)D_s]=1+u(t).

Except at irrelevant integer endpoints, the velocity branches are the
unit cells (k,k+1). The exact common-output identity is

    X_t(b_s+D_s[z+1+u(t)])=X_t(b_s+D_s z)                (BFP9)

whenever z and z+1+u(t) lie in consecutive branch cells. Equivalently,
if phi is the fractional part of z, the condition is phi+u(t)<1.

Let

    L_k=(k,k+1/2),       H_k=(k+1/2,k+1).

Every z in L_k has an admissible outgoing edge z->z+1+u for ALL
u in (a,b). Every z in H_k has an admissible incoming edge
z->z-1-u for ALL u in (a,b), because phi-u>0. Equalities at endpoints
affect only null sets. This full degree on each half-cell is why no
vanishing endpoint-overlap weight appears in the quantitative proof.

Fix an integer M>=2. Define E_M as the integral of
|f(z+1+u)-f(z)|^2 dz du over all admissible outgoing edges with
u in (a,b) and BOTH endpoints in (-M-3,M+3). For every half-cell used
below (indices between -M-1 and M), its outgoing or incoming edge
energy is at most E_M. In the incoming case change variables
z_source=z-1-u, whose Jacobian in z is one.

Applying BFP7 to the outgoing shifts on L_k and the incoming shifts
on H_k gives

    integral_{L_k}|f-l_k|^2 <= K_w E_M,
    integral_{H_k}|f-h_k|^2 <= K_w E_M,                  (BFP10)

where l_k,h_k are the corresponding half-cell means.

## 4. Connecting all the half-cell means

First connect successive lower halves. Set m=(a+b)/2 and
ell_0=(1/2-m)/2. Use outgoing edges with

    z in (k,k+ell_0),       u in (a,m).

Their source lies in L_k and their target lies in L_{k+1}. Since b<=1/2,

    ell_0>0,    ell_0>=w/4,
    area of this edge rectangle = ell_0 w/2 >= w^2/8.

Apply |l_k-l_{k+1}|^2<=3(|l_k-f(z)|^2+
|f(z)-f(z+1+u)|^2+|f(z+1+u)-l_{k+1}|^2) and integrate over that
rectangle. Each endpoint variance has multiplicity at most w/2.
It follows that

    |l_k-l_{k+1}|^2 <= 24(w K_w+1)w^(-2) E_M.           (BFP11)

Next connect H_k to L_{k-1}. Use source points whose fractional part
lies in (1/2-a/2,1/2), and all u in (a,b). The target fractional part
lies strictly between 1/2 and 1. The edge rectangle has area aw/2,
and each endpoint variance has multiplicity at most w. Thus

    |l_{k-1}-h_k|^2 <= 6(2w K_w+1)(aw)^(-1) E_M.        (BFP12)

These two finite families connect every half-cell in (-M,M) to L_0.
No irreducibility statement for an unproved Markov chain is needed.

For a uniform explicit bound, choose fixed strip constants

    a_* = inf_{s in [s_-,s_+]} (t_0-s)/h(t_0) >0,
    w_* = inf_{s in [s_-,s_+]}
                    [(t_1-s)/h(t_1)-(t_0-s)/h(t_0)] >0,
    K_* = 16 ceil(2/w_*)^3,
    C_* = 24(K_*+1)[w_*^(-2)+(a_* w_*)^(-1)].

The strict positivity of w_* follows also from
w_s=(t_1-t_0)h_s/[h(t_0)h(t_1)]. Since w<=1/2, C_* bounds both
coefficients in BFP11--12. Along at most M+1 lower-half links,
Cauchy--Schwarz bounds the squared mean difference by
(M+1)^2 C_* E_M. Add one upper-half link where needed. Combining
with BFP10 and summing the half-cells proves the convenient bound

    integral_{-M}^M |f(z)-c|^2 dz
        <= C_M E_M,
    c=average_{(0,1/2)} f(z),
    C_M=24(M+2)^3(K_*+C_*).                              (BFP13)

All means and estimates use ordinary Lebesgue measure. In particular
0<=c<=1 when 0<=f<=1.

## 5. Return to the actual field-observation error

Define

    D_min=P/(T-s_-),      D_max=P/(T-s_+),
    M=ceil(R/D_min)+2,
    R'=D_max(M+4).

Because 0<=b_s<D_s and D_min<=D_s<=D_max, every |v|<=R maps into
(-M,M). Every endpoint of an edge counted by E_M maps into
[-R',R']. These choices in particular ensure R'>R.

Use f(z)=F(b_s+D_s z), and choose the mean c in BFP13. It is explicitly

    c(s,U,F)=2 integral_0^(1/2) F(U/h_s+(P/h_s)z) dz.      (BFP14)

This is a measurable function of any additional measurable parameters
of F. The integer branch identity BFP9 and the squared triangle
inequality imply, at each admissible edge and its corresponding t,

    |F(v')-F(v)|^2
       <= 2|F(v')-Theta(t,X_t(v'))|^2
          +2|F(v)-Theta(t,X_t(v))|^2.                    (BFP15)

Here v'=v+P/h(t), so for fixed t the second endpoint change of
variables preserves dv. Moreover

    du/dt=h_s/h(t)^2,
    dz du = [h_s^2/(P h(t)^2)] dv dt.

Consequently, with h_s,max=T-s_-,

    E_M <= [4 h_s,max^2/(P h_min^2)]
           integral_J integral_{|v|<=R'}
                    |F(v)-Theta(t,X_t(v))|^2 dv dt.      (BFP16)

The factor four pays both endpoints. The finite endpoint restriction
in E_M makes the bound by the displayed larger velocity box legitimate.

Multiplying the left side of BFP13 by D_s and then by ||r||_infinity,
and using r>=r_{R'} on the right side of BFP16, proves BFP3. For example
one may take

    C_R = 4 ||r||_infinity D_max C_M
                          h_s,max^2/(P h_min^2 r_{R'}).   (BFP17)

The bound is uniform in s,U and B_t, hence in the entire inherited
path after conditioning. Since M and R' grow at most linearly in R,
BFP4 yields r_{R'}^(-1)<=C(1+R)^(1+m), while C_M grows cubically.
This proves BFP5.

## 6. Scope and immediate interface

BFP3 is suited to F=E[I | S,Y,V_*] in an experiment carrying an
immutable [0,1]-valued label I and ONE common spatial decoder Theta.
It controls the conditional initial-velocity variation of that label
by the actual field-observation risk on a finite larger velocity box.
Conditional variance of I given those data remains a separate,
nonnegative piece of the observation risk and must also be retained.

Cross-path/cohort comparison, large-path tails, the receiver tail and
an endpoint ground are not silently included in BFP3. On a bounded
inherited-path event, the observation velocities V_t=v+A_t are bounded
on the finite right-side box; a positive ground with compact lower
bounds can then be removed at its explicitly paid minimum. OPF's
uniform positive path-conditioned spatial density on one central box
can compare the constants c(s,Y). These are the inputs for a separate
global weak Poincare/positive-risk theorem.

There is no uniform whole-line spectral-gap claim. For Student tails,
far-tail threshold labels can have label mass of the order of a tail
probability while their transition-zone error is smaller. A cutoff
and its actual receiver tail are therefore mathematically meaningful.

The native research family has not been shown to possess BFP1, its
independent product coordinate, or its exact same-output edge identities.
BFP supplies a quantitative test mechanism for that representation only.

## Exact dependencies and audit boundary

- OPF: `spatial_old_product_fibers_force_moment_ellipticity_and_label_rigidity.md`,
  blob `c4d9f88a7c9c197923d7311e15b0b13fe8a15364`, read in full.
- Independent OPF audit: `../audits/alternate_audit_old_product_fiber_rigidity.md`,
  blob `2bf927b617720be90295e400b365045f43df3594`.
- RVP: `../../2026-11-14-continuation/notes/real_line_singular_carrier_persists_from_full_product_sources.md`,
  blob `84fecb4a1221fbe7e15d40527bbe12e2fd4581a1`, read in full.
- RFD: `../../2026-11-14-continuation/notes/the_existing_singular_carrier_can_have_exact_velocity_fiber_dispersion.md`,
  blob `01247222d44e74581368a4be0da26e4e6631f58d`, read in full.

The lower/upper half-cell split was suggested by /root/spatial_trace;
the explicit finite-chain proof, finite observation box and polynomial
receiver dependence were derived here. No external regularity theorem
is used in BFP6--17.
