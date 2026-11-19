# A bridge-conditioned fan gives a common completed-current floor

Date: 2026-11-18 UTC. Author: `/root/communication`.
Identifier: **BRF31**, version 1.
Status: proved smooth actual-proximal theorem and exact conditional
native comparison gate; independent audit requested. The current is
response weighted. Its native receiving-work comparison remains open.

## 1. Precise source and regularity scope

Work in one spatial and velocity dimension. Let h_i>=0, i=0,1, have
the original full increment-even source inequality

    (T+L_(k_i))h_i<=A,  lambda<=k_i<=Lambda,
    T=partial_t+v partial_x,
    D_i(t,x,c)=inf_v [h_i(t,x,v)+b(v-c)^2].               (BRF1)

The theorem assumes a globally defined smooth UNIQUE actual proximal
winner g_i, with the differentiability and moment conditions of FRC31.
It is a theorem in that smooth actual class, not a claim that every
native epigraph has such a selector. Full source validity is required
where the following estimates are used. A source supplied only before
a classical box exit retains that exit and its additional response
comparison; no stopped-map derivative is silently used.

Suppose the initial anchor positions and velocities are in a fixed
compact, the initial minima are bounded, and their genuine finite
receiving seeds give, for all prescribed sufficiently large finite R,

    sum_i integral_(R<=|z|<=2R) D_i(0,x_i,z)dz
                                                <=C R^(1+sigma).
                                                               (BRF2)

This is the ordinary SOF/BSC entrance estimate. The largest receiving
radius is fixed before the native index; no uniform infinite-radius
seed is substituted at a finite native stage. One can choose SAME
endpoints z_+ in [R,2R], z_- in [-2R,-R] for both colors with

                        D_i(0,x_i,z_+/-)<=C R^sigma.       (BRF3)

Apply averaging to the sum of the two nonnegative initial heights
on each interval. The selected endpoints may depend on the fields;
all bounds below are uniform over their indicated intervals.

The complete sources used are SOF 8722c1037b5281e83375a0a2b2e89c891a4c2300,
SOP 0712ee799c77f8e15491e2fda3b19538446cceab, BSC31 v1
d7ac993709eb01ddea91d1eb726114624cca5700, PHJ31 v1
6691808b01027be07e08548011abd78644948d47, and FRC31 v2
0160af071617e7290ebbe6492c7bc359d8d25603. The common-receiver estimate
in Section 5 is LNC, 328b3ae71a3e28ce788c4cd4611d394df500bdce.

## 2. The actual terminal-center conditioning and its paid drift

Fix a warm terminal time T>0 and an independent initial parameter Z.
The original actual center is C_t=Z+sqrt(2)a B_t. Conditional on
Z=z and C_T=c, it is exactly

    C_t=(1-t/T)z+(t/T)c+sqrt(2)a beta_t,                    (BRF4)

where beta is a standard Brownian bridge from zero to zero, independent
of z,c in the joint Gaussian decomposition. The physical selector and
its evolving X are unchanged. In its bridge filtration,

    dC_t=[(c-z)/T+r_t]dt+sqrt(2)a dW_t,
    r_t=-sqrt(2)a beta_t/(T-t).                            (BRF5)

The additional drift is not ignored or assigned the original zero-drift
law. Its useful bound is an L1-in-time bound, not a false L2 bound:

    E (integral_0^T |r_t|dt)^2<=C_T a^2.                  (BRF6)

Indeed Minkowski and E beta_t^2=t(T-t)/T reduce the left square root
to sqrt(2)a integral_0^T sqrt(t)/(sqrt(T)sqrt(T-t))dt, which is finite.
Also E|integral beta_tdt|<=C_T.

At every true proximal winner, p_i=D_(i,c)=2b(C-g_i), p_i^2<=4bD_i,
and D_(i,cc)<=2b. The full minimizing comparison from BSC gives

    H_i:=Th_i(t,X_i,g_i)
       <=A+C_b D_i^(1-sigma/2)-(lambda/2)P_i,             (BRF7)

where P_i is any prescribed finite positive receiving-curvature
integral, or the full one if its original-law passage is justified.
The negative receiving tail is paid by
`delta_w^2 h_i>=-2 min(b|w|^2,h_i)`; it is not censored.

On the conditioned actual smooth flow, Itô's formula therefore gives

    dD_i=[H_i+a^2 D_(i,cc)
                   +p_i((c-z)/T+r_t)]dt+sqrt(2)a p_i dW_t.
                                                               (BRF8)

First localize its height and phase, apply (BRF7), and then remove the
localization. BDG, p_i^2<=4bD_i, (BRF6), and Young's inequality yield

    E sup_(t<=T) D_i(t)
          <=C_(b,T,A)[1+D_i(0)+|z-c|^2+a^2].              (BRF9)

For clarity, the drift contribution is at most
`2sqrt(b)sqrt(D_*)[|z-c|+integral|r|]`; its square is paid by Young.
The martingale maximum costs at most a small multiple of E D_* plus
C a^2 T. The sublinear term integral D^(1-sigma/2) is absorbed in
the same way. Thus (BRF9) does not use an unconditioned expectation
bound on a future-conditioned path. It also supplies nonexplosion
through |g_i-C|^2<=D_i/b.

## 3. The signed ramp, rather than its absolute energy, forces outward endpoints

Take |c|<=C_0, a<=R and z=z_+>=R. Use the SIGNED constant drift
`(c-z)/T` in (BRF8), retain D_i(T)>=0, and only now discard the
nonnegative curvature. Since

    integral_0^T p_i dt
          =2b[integral_0^T C_tdt-(X_i(T)-x_i)],

one obtains

    X_i(T)>=x_i+T(z+c)/2+sqrt(2)a integral beta_tdt
       -T/(2b(z-c)) [D_i(0)+AT+C_b integral D_i^(1-sigma/2)dt
                         +2ba^2T+integral p_i r_tdt+M_T].
                                                               (BRF10)

Here M is the same martingale in (BRF8), with its literal sign.
Bounding its absolute value is harmless for the following lower bound.
By (BRF3), (BRF6), (BRF9), Cauchy--Schwarz and BDG,

    E sup D_i<=C R^2,
    E integral D_i^(1-sigma/2)dt<=C R^(2-sigma),
    E|integral p_i r_tdt|+E|M_T|<=C aR.                  (BRF11)

Thus the positive part of the outward deficit obeys

    E[x_i+T(z+c)/2-X_i(T)]_+
        <=C[R^(sigma-1)+R^(1-sigma)+a+a^2/R+1/R].        (BRF12)

For z=z_-<=-R the same calculation with the opposite sign gives
the identical bound on `E[X_i(T)-x_i-T(z+c)/2]_+`.

Choose a=R^gamma with sigma/2<gamma<1, or any a=o(R) for the coarse
floor alone. Divide (BRF12) by R: every term tends to zero for every
0<sigma<2. Given fixed J,C_0>0, bounded anchor positions, and T in a
fixed compact subset of (0,infinity), choose one sufficiently large
FINITE R. Markov's inequality then gives, uniformly in |c|<=C_0,

    P_beta{X_i(T;z_-,c)<=-J,
                    X_i(T;z_+,c)>=J}>=1/2,  i=0,1.     (BRF13)

The source and endpoints, followed by R and a, are fixed before the
native limit. The threshold can be chosen uniformly in a warm time
interval. This calculation does not require a negative-log waiting
gain or the condition E Q_0+E Q_1<T.

## 4. A common joint space--center response-current floor

Use the actual independent initial prior

    p_(3R)(z)=(3R)^(-1)cos^2(pi z/(6R)) 1_(|z|<3R).

The joint density of (Z,C_T) is exactly
`p_(3R)(z) gamma_(2a^2T)(c-z)`. Conditional on these variables,
the bridge beta in (BRF4) is independent. For fixed beta,c, the map

                    F_i(z)=X_i(T;z,c,beta)

is nondecreasing. Indeed the two center paths differ by
`(1-t/T)(z_2-z_1)>=0`, and the actual proximal winner is nondecreasing
in its center. Scalar smooth ODE comparison up to T, followed by
continuity, proves the assertion even though the center difference
vanishes at T. Its derivative at FIXED terminal c is exactly

    partial_z F_i=W_i=J_i-Q_i,
    J_i=integral_0^T K_(i,r)dr,
    Q_i=T^(-1)integral_0^T r K_(i,r)dr,
    K_(i,r)=g_(i,c)(r) exp(integral_r^T g_(i,x)(s)ds).
                                                               (BRF14)

Thus W_i is the same nonnegative response in FRC31, without changing
either the original prior or the actual physical flow. Define the
positive joint response current

    m_(W_i)(dx dc)
      =E_beta integral p_(3R)(z)gamma_(2a^2T)(c-z)
                    W_i(z,c,beta) delta_(F_i(z))(dx) dz dc.
                                                               (BRF15)

On the event in (BRF13), the ordinary one-dimensional change of
variables for the smooth monotone map F_i gives, for every nonnegative
test function phi supported on [-J,J],

    integral_(z_-)^(z_+) p_(3R)(z)gamma_(2a^2T)(c-z)
                              W_i phi(F_i(z))dz
                         >=j_* integral_(-J)^J phi(x)dx,

    j_*=[12R sqrt(4pi a^2T)]^(-1)
                       exp[-(2R+C_0)^2/(4a^2T)]>0.       (BRF16)

The lower bound uses |z|<=2R and |c|<=C_0. In particular it retains
the exponentially small Gaussian price of combining a remote initial
center with a bounded terminal center. It is not a uniform-in-R
constant. Integrating in the bridge yields a Lebesgue density satisfying

    f_(W_i)(T,x,c)>=j_*/2,
                |x|<=J, |c|<=C_0, i=0,1.               (BRF17)

Consequently the common part

    eta_T(dx dc)=1_(|x|<=J,|c|<=C_0)
                 min(f_(W_0),f_(W_1))(T,x,c) dx dc

has mass at least `2J C_0 j_*`. Choosing the minimum of this positive
constant over a fixed warm time interval gives the same conclusion
after integrating in T. Both R and a are fixed BEFORE the native
index tends to its limit. No inequality for E Q_0+E Q_1 is required.

For a rough limiting monotone map, the corresponding completed image
current can assign mass to intervals skipped by a jump. Thus (BRF17)
alone does not identify a limiting current with an original receiving
population. The theorem above is an actual smooth-stage response
statement; it asserts neither uniform integrability of W_i nor
domination of its limiting current by the unweighted native law.

## 5. The exact additional native comparison now needed

At each smooth stage let mu_i(T) be the ORIGINAL law of (X_i(T),C_i(T)).
Since m_(W_i) is response weighted on this same law, it is absolutely
continuous with respect to mu_i. Hence so is eta_T. Write

                  r_i(T,x,c)=d eta_T/d mu_i(T).           (BRF18)

This is the Radon--Nikodym derivative only of the common part, not the
full pathwise response W_i. Suppose the original complementary native
fields give a common spatial decoder G in [0,1]. On a fixed valid
source and height compact K_H, use the actual receiving comparison

    |G(T,X_i)-i|<=C_H alpha [P_(i,R_H)+D_i+1].             (BRF19)

Here R_H is a finite receiving radius fixed before the native index.
This is the form supplied by the common-velocity receiving comparison;
when its additional hypotheses are not supplied, (BRF19) is an explicit
premise of the following conditional transfer. In particular, the
coarse theorem for two arbitrary h_i does not supply a native decoder.

Since G+(1-G)=1, the exact common-current payment is

    eta_T(1)<=C_H alpha sum_i E[r_i(P_(i,R_H)+D_i+1)1_(K_H)]
                              +sum_i eta_T(K_H^c).       (BRF20)

The original source ledger is normally integrated in T. Accordingly
integrate (BRF20) over a fixed warm interval; do not insert a nonexistent
pointwise-in-T curvature bound. A sufficient new estimate is finite
common-part weighted receiving work, with alpha times that work tending
to zero, together with small common-current mass outside K_H. Such an
estimate would contradict the positive floor (BRF17).

An alternative exact sufficient gate uses common-part RN tails. For
every L>0, split the two integrals in the identity
`eta_T(1)=sum_i integral |G-i|d eta_T` according to r_i<=L. Then

    eta_T(1)<=C_H alpha L sum_i E[(P_(i,R_H)+D_i+1)1_(K_H)]
                +sum_i eta_T{r_i>L}+L sum_i mu_i(K_H^c). (BRF21)

The same inequality holds after integrating in T. All three terms are
literal: neither a small unweighted exit probability nor a height
cutoff pays response-weighted mass without the displayed RN split.
For example, at |c|<=C_0 and D_i<=H the true winner lies in
`|g_i|<=C_0+sqrt(H/b)`, so R_H and the receiving compact are finite.
The unweighted height tail can then be paid by the original D moment.
Any original box exit remains in K_H^c and requires its own source
construction or the last term in (BRF21). No new stopped flow has been
substituted for the ordered fan.

Both (BRF20) and (BRF21) are weaker than uniform integrability of the
raw W_i. The BPF/FRC obstruction to that stronger property therefore
does not decide either gate.

There is already one exact source-compatible derivative payment. With
zeta=-p_(3R)'/p_(3R) and xi=B_T/(sqrt(2)aT), the full-state FRC Stein
identity gives, as signed measures,

    partial_x m_(W_i)
                    =E[(xi-zeta)delta_(X_i(T),C_i(T))].   (BRF22)

Consequently

    integral |G(T,x)-i| |partial_x f_(W_i)|(dx dc)
       <=E[|xi-zeta||G(T,X_i)-i|]
       <=||xi-zeta||_2 sqrt(E|G(T,X_i)-i|).              (BRF23)

This uses only ordinary own-law fidelity. It pays decoder error
against the spatial variation of the response current, not against
its value. Replacing the required (BRF20) by (BRF23) without a further
argument would be a gap.

## 6. Weighted-height evolution exposes the remaining mixed term

The following smooth identities use the original, unconditioned law.
Suppress i, put p=D_c, q=D_x, H=Th at the true winner, and let t>0.
Then

    dD=(H+a^2D_cc)dt+sqrt(2)a p dB,
    J'=1-(partial_Z p)/(2b),
    Q'=g_c+g_x Q-Q/t,   W'=g_x W+Q/t.                   (BRF24)

All derivatives are along the same actual fan. Integration by parts
in the independent initial prior gives

    E[D partial_Z p]=E[zeta Dp-p^2-Jpq].                 (BRF25)

Using (BRF24), and assuming the displayed terms are integrable (or
first using valid smooth compact localizations), one obtains

    d/dt E[DJ]
      =E[JH+a^2J D_cc+D
                      +(p^2+Jpq-zeta Dp)/(2b)].         (BRF26)

The terminal Gaussian coordinate derivative has responses (Q,1) in
(X,C). Its integration by parts, combined with (BRF25), gives

    E[xi Dp]=E[Q(pq+D D_cx)+p^2+D D_cc],

    d/dt E[DW]
      =E[WH+a^2W D_cc
                    +(Wpq-(zeta-xi)Dp)/(2b)+DQ/t].      (BRF27)

For example the second formula also follows from (BRF22) applied to
the state function Dp: `E[W partial_x(Dp)]=E[(zeta-xi)Dp]`.
This checks the sign of the mixed term independently.

Inserting (BRF7) in (BRF27) would pay the genuine W-weighted positive
receiving integral if its remaining terms were controlled. The term

                         E[W D_c D_x]/(2b)              (BRF28)

is still present. Ordinary height and center-score moments do not
control it. A complementary identity for h_(0,x)+h_(1,x) at the SAME
velocity cannot cancel the two terms evaluated at different actual
winners and different spatial paths. Thus (BRF27) is an exact place
to apply genuinely complementary native structure; it is not already
a closed estimate. The common-current floor (BRF17), and the sharper
common-part alternatives (BRF20)--(BRF21), are the established advance.
The exact Holder target remains open.
