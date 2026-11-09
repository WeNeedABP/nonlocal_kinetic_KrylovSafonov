# Gamma-two curvature and the constant-total-age faces

Date: 2026-11-09 UTC. Author: `/root/receiving_trace`.
Abbreviation: ATF.
Status: **same-prior curvature estimate, exact usable faces, and an
explicit remaining characteristic-current criterion**.

The gamma-two replacement in GTR retains the correct negative
collision square. Its covariance can be tested using PSC's product
birth curvature without changing that prior. Constant total physical
age plus copy age DOES connect a paid fine face to a positive coarse
face. The available estimates do not yet control the entire
characteristic between them.

## 1. One source compatible with the constructions

Keep the original common Hunt law and immutable bit I, with full
increment-even row between lambda and Lambda. Use a genuine first
product source

    JF=kappa(v) int r_b(v')F(t,x,v')dv',
    B_t=zeta_tJ=m_t(dx,di)r_b(v)dv,
    B=1_(a<t<b)dt B_t,       b<T.                    (ATF1)

The smooth incoming multiplier is compactly supported. All first-source
survival is retained; there is no receiving selection or Borel birth
recoloring. Choose fixed Student receiver and observation velocity
noises with tail powers K_b,K_H:

    r_b(v)=c_b(1+|v|^2)^(-K_b/2),
    r_H(v)=c_H(1+|v|^2)^(-K_H/2),
    K_b,K_H>d+max(sigma,1+beta),
    0<beta<min(1,sigma).                            (ATF2)

Fixed positive scales can be inserted. Faster Student tails remain
upper dominated by a stable tail, have bounded relative derivatives,
and have finite `1+beta` moments. With compact incoming v, reduce
kappa by a fixed factor to make ATF1 a genuine subkernel. No lower
tail requirement forces a chosen subchannel to have exactly the
natural exponent `d+sigma`.

Use TFV's unchanged reflected copy

    k_tau=g_tau*(D_-tau)_#r_H,
    D_-tau w=(-tau w,w),       0<A_0<lambda.          (ATF3)

Reserve also a genuine pure-velocity source `f_H r_H(w)dw`, with
fixed f_H>0. The two marked channels can be reduced so their sum is
dominated by the original row. Marking changes no physical path.

Assume the total birth mass and moments used in PSC/QSR. For the
positive coarse tagged face assume in addition

    B_(t,i)(1)>=m_*>0,       i=0,1, a<=t<=b.         (ATF4)

This is available when both original tag masses are bounded below:
choose a large incoming ball using their uniform velocity moments,
let kappa equal a small positive constant there, and make its maximal
clock times `(b-a)` small. The excluded tail and earlier-source
probability then each cost at most a fixed fraction of each tag's
mass. All choices precede the native limit.

Set `mu_h=B R_h^T`, `nu_h=B(R_h^T)^2`, `P=mu_h C_tau`,
`Q=nu_h C_tau`, with current posteriors u and v. These are COMPLETE
capped measures of the same actual law and birth. Superscript o means
the interior physical-time restriction.

## 2. Gamma-two covariance with the same current field

At product birth, velocity derivatives transfer onto r_b, so

    ||D_v u_B||_infinity+||D_v^2u_B||_infinity<=C_b. (ATF5)

Before convolution with g_tau, the two fixed velocity noises have
exact density `H_tau(x,v)=tau^(-d)r_H(-x/tau)r_b(v+x/tau)`.
Its relative spatial derivatives cost `C/tau`. A sufficient copied
birth floor is

    B_t*k_tau(o)>=c tau^(a_0)<o>^(-m),
    m=K_b+K_H,       a_0=m-d.                       (ATF6)

Bound each Student factor below by its polynomial profile, and restrict
the g_tau convolution and the birth spatial measure to fixed compact
sets of positive mass. This proves ATF6. Under ATF4 it holds separately
for both colors. The generic additive-copy profile can replace ATF6
when sharper; the displayed finite powers are sufficient.

The finite `1+beta` receiver moment makes the weighted free-flight
error linear in actual age: integrate
`u |v'|[1+|x|^beta+|v'|^beta]` against the PRODUCT birth. Only a
beta spatial moment is needed. Actual-minus-free-flight is still O(u)
by the full even-row backward test. The copied source-time identity
still differentiates only the compact incoming kappa. The same facts
hold after two output velocity derivatives.

PSC's normalized current-posterior comparison consequently holds with
`epsilon=C tau^(-M_0)h` for a finite structural M_0. On `|o|<=R`,
when `epsilon R^m<=c`,

    int |delta_w^2u(o)|nu(dw)<=C_b,

and everywhere the independent genuine-copy bound is `C/tau`.
Gamma-two arrivals have the same uniform beta moment, and their
postbirth physical-time mass is O(h), since their mean age is 2h.

Keep the ACTUAL gamma-two coefficient covariance:

    c_Q(o,w)=Cov_nu(I,q(t,Z,w)|O=o),
    bar q_Q(o,w)=E_nu[q(t,Z,w)|O=o].

Binary conditional algebra and increment evenness give

    |c_Q(o,w)|<=C v(o)(1-v(o)),
    2int Q^o c_Q Delta_wu nu(dw)
            =int Q^o c_Q delta_w^2u nu(dw).          (ATF7)

Apply the preceding curvature estimate on a compact phase ball and
the `C/tau` bound on its beta-moment tail, as in PSC. This proves

    2int Q^o int c_Q Delta_wu nu(dw)
       <=C_b Risk(Q^o)+C tau^(-M)h^gamma_c,
    gamma_c=beta/m>0,
    M=1+M_0 beta/m>1.                              (ATF8)

Physical time is integrated throughout. The FULL negative square has
not been used and can be retained:

    -int Q^o int(bar q_Q-A_0)|Delta_wu|^2nu(dw)
                      <=-(lambda-A_0)D_u(Q^o).       (ATF9)

Thus u remains the exponential current field and c_Q remains the
actual gamma-two covariance. No refit or change of prior was hidden.
The explicit `v-u` term in GTR10 is separately paid by QSR's quadratic
interpolation, now using linear-age estimates. Copied total variation
O(h) pays both the reference-square prior difference and
`|Risk(P^o)-Risk(Q^o)|`, with finite polynomial copy-scale constants.

After the GTF transport estimate and its fast-Student extension, the
complete characteristic identity therefore has a bound of the form

    (partial_tau-partial_h)Risk(mu_h C_tau)
       <=C_b Risk(mu_h C_tau)
          -(lambda-A_0)D_u(Q^o)
          +C tau^(-N)h^gamma+E_cap,                 (ATF10)

with finite N and gamma>0, in the scope where its full entropy passage
has been justified. Frozen GTR/GTF establish that passage for sigma>1.
The covariance estimate above and the faces below do not themselves
use that restriction. An all-sigma entropy extension is a separate
legal-current input, not presumed merely by changing Student tails.

## 3. Constant total age connects usable faces

Fix `0<L<=1` and take the EXACT characteristic

    h=L-tau,            0<tau<L,
    r_L(tau)=Risk(B R_(L-tau)^T C_tau).             (ATF11)

It has `h'=-1`, precisely GTR's cancellation direction.

Assume the original ordinary posterior has native risk bound D through
T, with OPS's larger common-family future buffer. At the actual
source-selected exponential death, the original phase estimator has
error bounded by its maximal OPS error. Thus the COMPLETE own-cohort
risk satisfies

    Risk(B R_h^T)<=C D,          h>0.                (ATF12)

The source-selection indicator only decreases that original maximal
squared error. The true stopped phase and original initial tag are
retained. There is no copied estimator in ATF12.

For fixed h=L, let M_L be the alive occupation. Its interior arrival is
`M_L/L`. EBT's own posterior energy, restricted to the genuine fixed
pure-velocity source, gives

    f_H int M_L[true birth Bayes gap for r_H]
        <=Risk(B R_L^T)-Risk(B)<=C D.               (ATF13)

Jensen uses the canonical phase receiving trace to pay the true birth
Bayes gap; it does not equate that trace with a refitted birth posterior.
The vertical r_H observation of the interior arrival therefore has
risk at most `C D[1+(L f_H)^(-1)]`. The true cap has mass at most
`p exp[-(T-b)/L]`, p=B(1), and any binary observation of it has risk
at most a quarter of that mass.

As tau decreases to zero, `R_(L-tau)^T -> R_L^T` in total variation,
while C_tau converges weakly to the vertical r_H channel. A bounded
continuous estimator approximation gives the required LIMSUP bound

    limsup_(tau downarrow0) r_L(tau)
       <=C D[1+(L f_H)^(-1)]
                     +(p/4)e^(-(T-b)/L).           (ATF14)

Weak observation convergence alone does not assert equality of risks.
The estimate shows explicitly that h need NOT tend to zero at this
fine face. It is the same actual law throughout.

At the other endpoint, copied source-time regularity and the actual
short-age estimate give total-variation convergence at fixed copy L:

    lim_(tau upward L) r_L(tau)=Risk(B C_L)
                              >=c L^(a_0)>0.        (ATF15)

ATF4 and the colored version of ATF6 bound both birth-copy densities
below on a fixed output compact and a common physical-time strip.
Then integrate `P_0P_1/(P_0+P_1)>=min(P_0,P_1)/2` there. Exact
physical time is still observed.

Thus this characteristic has a native fine face and a positive
analytic coarse face. Its intervening current is the remaining issue.

## 4. The exact global-current criterion

Suppose a SAME-law bound along ATF11 proves

    d_tau r_L<=A_L(tau)r_L d_tau+e_D(d_tau),
    int_0^L A_L^+(tau)d_tau<=K_L<infinity,
    e_D^+((0,L))->0 as D->0.                        (ATF16)

Here e_D retains every cap and boundary contribution not already in
the fine face. Gronwall and ATF14 then yield

    c L^(a_0)
       <=e^(K_L)[C D(1+(L f_H)^(-1))
                    +(p/4)e^(-(T-b)/L)+o_D(1)].     (ATF17)

For a contradiction the numerical cap condition must hold:

    e^(K_L)(p/4)e^(-(T-b)/L)<(c/2)L^(a_0).           (ATF18)

For instance, if K_L<=C L, small fixed L makes the cap exponentially
smaller than the polynomial coarse floor. A larger fixed terminal
buffer is another option when the same native construction exists on
that fixed horizon. The buffer and all fixed parameters precede the
native limit. The amplification factor in ATF18 is not dropped.

ATF8--10 do NOT establish ATF16. Near tau=0 along ATF11 one has
`h=L-tau>=L/2`; already the curvature remainder is bounded only by

    C tau^(-M)(L-tau)^(gamma_c),       M>1.          (ATF19)

This upper bound is not integrable at zero. That is a failure of
this estimate to pay the whole path, not proof that the actual signed
current diverges. The transport small-h estimate has the same scale
incompatibility. The negative square ATF9 remains available for a
sharper bound; it has not been shown to absorb ATF19.

Conversely, the fast increasing schedule `h=eta tau^A` used in PSC
makes those remainders integrable and has a paid birth fine face, but
has h'>=0. MRA then retains `(1+h')partial_h r` and its second-prior
action. It is not a characteristic of ATF10. A positive differentiable
h with h'=-1 starting at zero cannot also have `h(0+)=0`: its solution
is exactly `h=L-tau`.

The new exact gate is control of the FULL finite-age end of ATF11,
or a signed return mechanism that changes h while retaining the
actual age-prior action. The fine face ATF14 is already available.
No unrestricted communication or Hölder theorem is claimed.

### 4.1. The cap derivative can be paid exactly, without a copy clock

This addendum strengthens the cap bookkeeping in ATF16--18; it
does not resolve the interior current in ATF19. Preserve v1, blob
`5cc6d8fdf60ac03e9f522b36f5e7f6ca2764e260`, under `versions/`.

Write

    c(h,tau)=Risk(mu_(h,cap) C_tau),
    r^o(h,tau)=Risk(mu_h^o C_tau),
    Risk(mu_h C_tau)=r^o(h,tau)+c(h,tau).

Time is observed, so this splitting is exact. In GTR12 the complete
cap contribution is PRECISELY the fixed-h copy derivative

    E_cap=partial_tau c(h,tau).                      (ATF20)

Indeed the cap generator is frozen, while the copy satisfies TFV's
equation; its two terms are `A_0 D_u(P_cap)` and
`L_u(mu_cap[T_0,C_tau])`. Keeping this whole derivative, rather than
bounding either term by its absolute copy score, is essential.

Along h=L-tau, subtract the cap risk from the complete identity:

    d_tau r^o(L-tau,tau)
        =F_int(L-tau,tau)+partial_h c(L-tau,tau),    (ATF21)

where F_int is exactly the FOUR interior collision terms of GTR10
plus K_h. There is no remaining cap copy derivative.

The actual cap measure is

    mu_(h,cap)=int B(ds,dz,di)e^(-(T-s)/h)
                                      Q_(s,T)(z,dz'),

at its true time/phase record. Hence its fixed-law h derivative
is a POSITIVE colored measure, with weight
`(T-s)h^(-2)e^(-(T-s)/h)`. The perspective derivative of risk is
the squared current loss, between zero and one. Thus

    0<=partial_h c(h,tau)
        <=partial_h mu_(h,cap)(1),

    int_0^L partial_h c(L-tau,tau)dtau
        <=mu_(L,cap)(1)<=p e^(-(T-b)/L).             (ATF22)

This requires neither a copy-score bound nor an inverse power of
the fine copy floor. The positive derivative is merely integrated
in h. In particular it is not required to tend to zero with D
when L is fixed.

The interior fine face alone obeys

    limsup_(tau downarrow0)r^o(L-tau,tau)
                        <=C D[1+(L f_H)^(-1)],       (ATF23)

by the same estimator argument and ATF13, without a cap term.
The coarse interior face is still ATF15 because its cap vanishes
as h decreases to zero. If the full INTERIOR current can be
bounded by `A_L r^o+e_D`, with integrated A_L^+ at most K_L
and vanishing positive e_D mass, ATF21--23 give the cleaner
conditional inequality

    c L^(a_0)<=e^(K_L)[C D(1+(L f_H)^(-1))
                           +p e^(-(T-b)/L)+o_D(1)]. (ATF24)

This is the preferred exact cap formulation. The risk term in
the proof of ATF10 can indeed be kept as `C_b Risk(P^o)`, since
ATF8 and the QSR prior comparison were both interior statements.
The unresolved nonintegrable upper bound ATF19 is unchanged.

## Exact sources

- PSC, `product_birth_scores_control_short_actual_age_current.md`,
  `03efad28fe1f52d423ce4253a6cde9c6dc1738c4`.
- GTR, `gamma_two_resolvent_full_current_and_transport_remainder.md`,
  `ebacd3ea016f40c164bdae0aeab26e90531c616d`.
- GTF, `gamma_resolvent_transport_refit_at_fixed_copy_floor.md`,
  `a3bc2cce5aff504b131d53db6d4468c32f977156`.
- EBT, `exponential_source_posterior_receiving_trace.md`,
  `1dd8b14c7c326386d61b02519ead8a9cdb0bb2b7`.
- OPS v3, `ordinary_posterior_stopping_time_version.md`,
  `7490f296ef82a89051d6499fedfb818e1a974ef1`.
- TFV, `transported_fixed_velocity_observation_and_native_fine_face.md`,
  `68c81526cb857e6d7cbc8a123e24260e9ea595f0`.
- QSR v2, `quantitative_copied_source_refit_from_time_regular_birth.md`,
  `021ee2f2971ff65903a2f6c544bf7c9f722fa710`.

All source, physical-time, cap, full-tail and limit-order conventions
are retained. The exact target remains open.

