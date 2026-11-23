# Native cap geometry gives a uniform algebraic Gaussian fine face

Date: 22 November 2026. Author: `/root/proof_challenge`.
Identifier: **NCF35**.
Status: proved native geometric/observation estimate and a conditional
current-clock corollary; independent audit requested. No closing current
inequality is asserted.

## 1. Exact native inputs and cap constants

Use the complete ZBU32 source
`../../2026-11-19-morning-continuation/notes/native_zero_birth_union_source_budget.md`,
exact **13364903477669cc33c67f721b252a011b191c57**, in particular its
UNIT same-time modulus, ZBU4, and its actual classical receiving fields
ZBU6. Write these fields as F_i, i=0,1. On the complete approximation
box, for any two points z_0,z_1 at the SAME calendar time,

    F_0(t,z_0)+F_1(t,z_1)
      >=[2 exp(-c_0 alpha)-1-d_0(z_0,z_1)^alpha]/alpha,
    d_0(z,z')=(|v-v'|^8+|x-x'|^(8/(1+sigma)))^(1/8).       (N1)

This follows directly from the unit modulus of U: the two errors
in W_j contribute at worst -2 delta_j, while the two literal
corrections E_j are each at least delta_j. They cancel. The two
opposite-anchor barriers are each at least exp(-c_0 alpha)-1.
In particular N1 has no uncontrolled approximation error and gives

    F_0(t,z_0)+F_1(t,z_1)
                >=[1-d_0(z_0,z_1)^alpha]/alpha-2c_0.             (N2)

Use GCP35,
`communication_global_capped_native_pair_and_soft_killing.md`,
exact **37236ccd745edc8334a58a80269949704ba4821a**, with its unchanged
smooth cap phi and c_phi=phi(1) in (1/2,1). For definiteness take

    K=1/(16 alpha),       H=c_phi K,
    f_i=phi_K(F_i+b_R),       u_i=1-f_i/H.                       (N3)

The exterior barrier b_R is nonnegative and is K outside its source
collar. Choose R and then the classical stage so the entire active
cap box lies within the ZBU approximation and source boxes, as GCP
requires. Extend f_i by the literal constant H outside the collar.
No source pair with u_i>0 lies outside the box where N1 is valid.
For small alpha assume

                    2 exp(-c_0 alpha)-1>=5/8.                  (N4)

If c_0=0 this condition is automatic. Since 2K=1/(8 alpha), N4 is
more than sufficient for GCP's disjoint-activity condition. The
capped original source remains bounded by a structural constant C:
choose K R^(-sigma)<=1 before choosing the sufficiently large
classical stage. Neither the power k nor the parameter beta below
changes that source construction.

## 2. Active source pairs satisfy a uniform logarithmic height gap

If u_0(t,z_0)>0 and u_1(t,z_1)>0, then each F_i(t,z_i)<K.
Combining their sum <2K with N1 and N4 gives

                         d_0(z_0,z_1)^alpha>1/2.                (N5)

Put m_0=1/(2 log 2). For a pair with d_0<=1, the number
s=alpha log(1/d_0) belongs to [0,log 2]. Since
(1-exp(-s))/s decreases there and its terminal value is m_0,

    [1-d_0^alpha]/alpha >=m_0 log(1/d_0).

For d_0>1, nonnegativity of the heights gives the same lower bound
below. Thus EVERY active opposite source pair satisfies

    F_0(t,z_0)+F_1(t,z_1)
                   >=m_0 log(1/d_0(z_0,z_1))-2c_0.              (N6)

This is uniform in alpha and the classical stage. It is not an
extension of the native small-alpha expansion to arbitrarily small
distances: N5 excludes precisely those distances on the active
source set. The input cap threshold K, rather than only its plateau
value H, is essential here.

On an active point the concavity and endpoint values of phi imply
phi(s)>=c_phi s for 0<=s<=1. Consequently

                              f_i>=c_phi F_i.                  (N7)

## 3. Actual power colors and an intrinsic Gaussian observation

Fix beta>0 and 0<p<=1/4, and set

    k=beta H/p,       beta H>=1,
    w_i=u_i^k,       h_i=-log w_i.                              (N8)

Real powers are allowed; k>=1/p>=4 has the classical regularity
required by FPC. At an active source, -log(1-f_i/H)>=f_i/H.
For every opposite active pair, N6--8 therefore give

    p(h_0(z_0)+h_1(z_1))
       >=q log(1/d_0(z_0,z_1))-2 beta c_phi c_0,
    q=beta c_phi m_0.                                          (N9)

Let mu be ANY finite positive phase measure at this calendar time,
of mass M. It need not have a density or be supported on the active
sets. Use one common full phase Gaussian observation. The statement
also allows a common invertible linear change A_t of phase coordinates;
the source prior in the observation is then the pushforward A_t#mu.
Let Gamma be its positive covariance and assume, for r in (0,1],

    |pi_v A_t^(-1) Gamma^(1/2) xi|<=C_obs r |xi|,
    |pi_x A_t^(-1) Gamma^(1/2) xi|<=C_obs r^(1+sigma)|xi|.       (N10)

The usual kinetic Gaussian Gramian has this property with
r=(T-t)^(1/sigma), after the common terminal free-transport change
of coordinates; its fixed amplitude is included in C_obs. Only
the displayed covariance bounds and positivity are used here.

Write P=K_Gamma(A_t#mu), a_i=K_Gamma(A_t#(w_i mu)) and

                     E(r)=int P^(1-2p)a_0^p a_1^p.             (N11)

All weights and all three priors in this expression are the actual
ones. No change of carrier or posterior is made.

## 4. Uniform fine-face theorem at EVERY scale

JEM35,
`challenge_same_prior_joint_headroom_gaussian_exponential_moment.md`,
exact **c5d03e8118dcee2dbfcb4ab87d0aea1b8eecc1b1**, gives for its
two-slot measure Pi_2 of mass E(r), and any fixed 0<c<1/2,

    int exp[p(h_0+h_1)+cp(|xi_0|^2+|xi_1|^2)]dPi_2
                          <=(1-2c)^(-2dp) M.                  (N12)

Both slots are supported on their own active source sets. Here
xi_i=Gamma^(-1/2)(y-A_t z_i). By N10,

    d_0(z_0,z_1)
       <=C_1 r (1+sqrt(N)),       N=|xi_0|^2+|xi_1|^2,          (N13)

where C_1 depends only on C_obs,d,sigma. Indeed the velocity
difference is bounded by C r|xi_0-xi_1|, the position difference
by C r^(1+sigma)|xi_0-xi_1|, and the snowflaked position term
is bounded by C r|xi_0-xi_1|^(1/(1+sigma)).

N9 and N13 give

    p(h_0+h_1)+cpN
      >=q log(1/r)-2 beta c_phi c_0-q log C_1
                                  +cpN-q log(1+sqrt(N)).       (N14)

The last two terms have a finite lower bound depending only on
q,p,c. For example their negative part is at most

                 (q/2) log[2(1+q/(2cp))].                     (N15)

Integrating N14 with N12 proves the uniform estimate

                         E(r)<=C_(beta,p,C_obs) M r^q,
                         q=beta c_phi/(2 log 2),               (N16)

for EVERY r in (0,1]. The constant is independent of alpha, the
classical stage, the cap radius R, mu, and the scale r. It may grow
rapidly with beta and 1/p; no uniformity in those parameters is
claimed. An explicit valid constant is

    (1-2c)^(-2dp) exp(2 beta c_phi c_0) C_1^q
                           [2(1+q/(2cp))]^(q/2).

This is a full phase Gaussian estimate. It does not import the
original-fiber GLM/GRE estimates through spatial smoothing. There
is no additional exp(-const/alpha) floor: N5 and the Gaussian
source-pair noise jointly control the scales below that distance.

## 5. Zero births and the exact source rescaling

At the native anchors ZBU gives F_i(0,z_i)<=2 delta_j/alpha,
with b_R=0 there. The own cap equals F_i for sufficiently large j,
and the other cap is H. For each fixed alpha,beta,p choose j so that
the own birth tends to zero and beta F_i(0,z_i)/p tends to zero.
Then

                      w_i(0,z_i)=(1-F_i/H)^k ->1.              (N17)

For the two-atom entrance with fixed positive mixing weights, a
fixed nondegenerate coarse Gaussian thus gives a strictly positive
E(0), bounded uniformly below over normalized anchors in a fixed
compact phase set. The usual common translation/Galilean choice
puts the unit-distance native anchors in such a set. This remains
legal when beta depends on alpha: choose alpha and beta first and
the classical stage afterward. The source C in the capped-height
inequality stays structural.

FPC/VPC's exact source interpolation, with

                      c_power=kp=beta H,
                      d_power=1/(beta H),

has unfavorable scalar source at most

    2 beta C M^(d_power) E^(1-d_power).                         (N18)

It is not small as an E-equation source when beta is large. After
passing to F=E^(d_power), however, its contribution is exactly
`2C M^(d_power)/H`, as in VPC. This distinction is essential.

## 6. A precise remaining current criterion

Suppose, as an EXTRA premise on these actual native histories, that
the complete fixed-(p,k) current plus Gaussian copy obeys

    E' >= -gamma(p,k) E/(T-t)
                   -2 beta C M^(d_power) E^(1-d_power),        (N19)

where gamma is independent of alpha and the classical stage except
through its displayed arguments. This current inequality is NOT
proved here; the positive-gray-reservoir countertest shows why it
cannot be inferred from abstract cap source inequalities alone.
The SAME Gaussian covariance family is retained as k changes: in
particular its coarse covariance at t=0 is uniformly nondegenerate
and bounded, as required by the positive coarse face in Section 5.
One may not retune its amplitude to collapse with k and still use
that uniform lower face. If a proposed current estimate requires
such a retuning, its actual k-dependent coarse value must instead
be kept in N21, and the following criterion does not automatically
apply.

For a kinetic clock r=(T-t)^(1/sigma), N16 gives fine-face exponent
q/sigma for E. Put a=gamma(p,k)/(beta H). If

                    gamma(p,k)<beta c_phi/(2 sigma log 2),
                    a<1,                                      (N20)

then the weighted terminal value of F vanishes. The exact integrating
factor calculation yields

    E(0)^(1/(beta H))
         <= 2CT M^(1/(beta H))/[H(1-a)].                        (N21)

For a normalized entrance M=1, the left side stays uniformly
positive as H->infinity (and tends to one if beta H->infinity),
while the right side tends to zero, provided a stays bounded away
from one. This would contradict the native family.

For example, for fixed p>0, a bound gamma(p,k)=o(k) as k->infinity
would suffice: for each H choose k>=1/p so large that
gamma(p,k)/k < p c_phi/(4 sigma H log 2), and set beta=kp/H.
Then N20 holds with a<=c_phi/(4 sigma H log 2), which tends to zero.
The growing fine-face constant in N16 causes no problem in this
conditional argument: at each fixed H,k the terminal limit is taken
first. The classical birth and source approximation are chosen after
H,k. No current estimate with this sublinear dependence is supplied.

The new established conclusion is N16 with its native normalization
and exact parameter order. The current/copy bound N19, including the
actual gray history and all receiving terms, remains the bottleneck.
