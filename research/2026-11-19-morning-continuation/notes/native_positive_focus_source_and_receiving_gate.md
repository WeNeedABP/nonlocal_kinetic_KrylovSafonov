# PAF32: every positive selected focus age meets the receiving gate

Date: 19 November 2026 UTC. Author: `/root/native_law`.
Status: conditional sharp-family source construction and exclusion;
independent audit requested. Zero-age selection and realization of the
sharp family remain explicit premises, not proved conclusions.

The positive-age branch of the quadratic FAN normalization needs NO
uniform positive lower age. Its actual source and its ordinary-time
receiving mass both scale with that same age. The full original-x
construction VSG32 removes the former endpoint-cohort/position-metric
obstacle. This note proves the nonnegative original fields by an actual
predicted-anchor expectation, rather than propagating a backward PDE
comparison in the wrong direction.

## 1. Exact conditional input

Read sources: FAN32, `receiving_future_focus_normalization_ledger.md`,
blob `d35eba7d6717aad0fd4777f29a44164e2650a58b`; QFA32,
`receiving_quadratic_focus_age_penalty.md`; QAF32,
`alternative_quadratic_focus_penalty_boundary_term.md`; ZBU32,
blob `13364903477669cc33c67f721b252a011b191c57`; and VSG32,
`native_velocity_only_synchronous_small_gap_gate.md`, blob
`d886512797f8cd866949ad27751d2138b5a099c5`, independently audited in
`audits/receiving_audit_velocity_only_synchronous_small_gap_gate.md`,
blob `2ee4919e39d4481a94819263bb9b2916b7a5b219`.

The expectation argument extends MAP29's actual opposite-anchor
construction, source blob `e9f02d2a93d73c5b5c2eb4af031deccbac603d63`
and audit `a58028c2d0efe333b45b133ed3beffce84c4996d`.

Fix k=1+sigma, N=8, and a structural number

    1/k<theta<1/sigma,  beta=theta alpha,
    kappa=1-sigma theta>0.

Take alpha sufficiently small that beta<1 and alpha is below all
inherited native and stable-moment ceilings. Let A>=1, epsilon>0,

    D_(A,tau)(xi,zeta)
        =[|zeta|^N+A^N|xi+tau zeta|^(N/k)]^(1/N),
    F(d,tau)=d^alpha[1+tau^2/(epsilon^2 d^(2sigma))]^(beta/2).
                                                               (PAF1)

Use the continuous value F(0,tau)=0. It exists since alpha-sigma beta>0.
Suppose an exact native profile W and two anchors z_i=(x_i,c_i) have

    W(0,z_i)=i,  D_(A,a0)(z_1-z_0)=1,
    0<a0<=epsilon,  A^k epsilon<=1.                   (PAF2)

Assume that throughout 0<=t<=a0 the SAME sharp family gives

    |W(t,z)-W(t,z')|
       <=F(D_(A,tau)(z-z'),tau)/F(1,a0)
                         for EVERY tau>=0.           (PAF3)

It suffices to have the indicated ages used below, but (PAF3) is the
clean global-supremum premise of FAN. Do not infer it from a pair-specific
focus or from the usual joint Holder bound with constant C>1.

Assume also the original anchor martingale realizations used in MAP:
from z_i an actual original full-row process has X'=V, even row in
[lambda,Lambda], full stable moment control, and

                         E_i W(t,Z_t)=i.             (PAF4)

This is a pre-existing native/original-law input. The auxiliary VSG law
below is different and has to pay its own source. For a classical exact
profile (PAF4) follows from its original martingale problem and growth;
for a native profile use the audited original-law passage, not an
exceptional-value substitution. The classical approximation and full
receiving corrections are specified in Section 4.

## 2. Uniform full-tail barrier action

Choose one fixed smooth nondecreasing majorant psi(d)>=d, equal to d
for d>=1/2 and constant rho>0 near zero, with rho<1/2. In anisotropic
coordinates (eta,zeta), write

    d(eta,zeta)=[|zeta|^N+|eta|^(N/k)]^(1/N),
    B_tau(eta,zeta)=F(psi(d(eta,zeta)),tau)/F(1,a0).
                                                               (PAF5)

Since N/k>2, the flattened composition is C2. The radial logarithmic
derivative of F is between (alpha-sigma beta)/d and alpha/d. Thus
psi preserves the majorant and its value at d=1. For 0<=tau<=epsilon,

    B_tau>=exp(-c_b alpha),
    c_b=-log(rho)+(theta/2)log 2.                     (PAF6)

For every linear increment direction (ell w,w), |ell|<=1, the complete
paired receiving action satisfies the UNIFORM estimate

    sup_(eta,zeta) int |delta_(ell w,w)^2 B_tau|nu(dw)<=C alpha,
                 0<=tau<=a0<=epsilon.                (PAF7)

Here C depends on fixed structural parameters and psi, but not on
A,epsilon,a0 or alpha in its fixed small interval. A direct proof is
as follows. The base psi(d)^alpha has global bounded second derivatives
of size C alpha in these Euclidean directions. Outside the flattened
region its logarithmic derivatives obey |D log d|<=C/d and
|D2 log d|<=C/d^2 for d>=1; the eta derivatives decay even faster.
For |w|<=1 this gives C alpha |w|^2. For |w|>1 the metric triangle
inequality for d and a split according as the sender radius is larger
than twice the increment radius give

    |delta^2 psi(d)^alpha|
             <=C alpha (1+|w|)^alpha log(2+|w|).

This has a uniform finite stable integral when alpha<=sigma/4.
The age correction

    psi(d)^alpha{[1+s^2 psi(d)^(-2sigma)]^(beta/2)-1},
                     s=tau/epsilon in [0,1],

has globally bounded value and second derivatives of size C alpha.
Indeed its large-d size is C beta d^(alpha-2sigma), with derivatives
decaying further, while psi>=rho removes the origin. Its second
difference is bounded by C alpha min(|w|^2,1). Division by
F(1,a0) in [1,2^(beta/2)] does not enlarge these bounds. This proves
(PAF7), including every outer mark.

In original variables put tau(t)=a0-t and zbar_i(t)=(x_i+t c_i,c_i),

    B_i(t,z)=B_(tau(t))(
          A^k[x-x_i-t c_i+tau(t)(v-c_i)],v-c_i).
                                                               (PAF8)

Its focused coordinate is constant under T=partial_t+v.grad_x.
Consequently

    T B_i=- beta tau(t) B_i /
          [epsilon^2 psi(d)^(2sigma)+tau(t)^2]<=0.    (PAF9)

For a physical velocity jump, the increment direction in (PAF8) is
(A^k tau(t)w,w), so (PAF7) gives A_(B_i)<=C alpha. Notice that
|T B_i| need NOT be O(alpha): only its favorable upper sign is used.

## 3. Actual opposite-anchor nonnegativity

Fix an observation time t<=a0 and an observation point z. Along the
ORIGINAL anchor process from z_i, for 0<=s<=t define

    xi_s=x-X_s-(t-s)V_s,  zeta_s=v-V_s,
    J_s=F(psi(D_(A,tau(t))(xi_s,zeta_s)),tau(t))/F(1,a0).
                                                               (PAF10)

Here tau(t) is held FIXED while s varies. The focused coordinate in
J_s is

    A^k[x+tau(t)v-X_s-(a0-s)V_s].

It has zero continuous material drift along X'=V. A velocity jump w
changes it by -A^k(a0-s)w and changes zeta_s by -w. The coefficient
A^k(a0-s) is bounded by A^k a0<=1. Thus (PAF7), on this actual
original law, gives

    E_i J_t<=J_0+C alpha t=B_i(t,z)+C alpha t.        (PAF11)

Dynkin's identity is first localized. The full growth exponent alpha
is below the spare stable moment exponent, so the literal unbounded
receivers and endpoints are uniformly integrable and the localization
can be removed. No jump tail is replaced by a bounded surrogate.

At s=t, (PAF3) and the majorant psi show
|W(t,z)-W(t,Z_t)|<=J_t. Taking expectations and using (PAF4) gives

    W(t,z)<=B_0(t,z)+C alpha t,
    1-W(t,z)<=B_1(t,z)+C alpha t.                    (PAF12)

This is the required future nonnegativity statement. It follows from
the actual original anchor martingales and the common sharp family.
It does not assert forward propagation for a backward parabolic PDE.

Choose a structural C_* large enough and set

    G_i=B_(1-i)-1+C_* alpha t,
    h_i=[i+(1-2i)W+G_i]/alpha.                       (PAF13)

Then h_i>=0 globally on [0,a0], and h_i(0,z_i)=0 exactly. The latter
uses the selected unit focused radius and psi(1)=1. By (PAF9) and
(PAF7), if the original W solves its equation,

    (T+L_k)h_i<=C_0                                  (PAF14)

with C_0 STRUCTURAL, independently of A,epsilon,a0. A large negative
material derivative remains favorable and is not replaced by an
absolute-value estimate. Also G_i>=-c_b alpha.

## 4. Classical receivers, actual laws, and limit order

For an exact native profile use its CPB/ZBU classical W_j, residual
r_j->0, approximation error delta_j->0 on growing boxes, and full
cutoff correction

    E_j=delta_j+2M_j[chi(v/R_j)+chi(x/R_j)],
    h_(i,j)=[i+(1-2i)W_j+G_i+E_j]/alpha.             (PAF15)

The proof of global nonnegativity is exactly ZBU6 with (PAF12) in
place of ZBU2. Each complete receiver, including outside the original
source box, is still the value in (PAF15). At fixed alpha and the
already selected A,epsilon,a0, the growth constants may depend on
those parameters, but the exponent can be 2alpha below beta_stable.
The source bound on the original box is

    a_j=C_0+[r_j+C_cut M_j R_j^(-sigma)]/alpha -> C_0,
    h_(i,j)(0,z_i)<=2delta_j/alpha.                  (PAF16)

Apply the ACTUAL synchronous velocity-only pair of VSG to these two
separate fields with b=1. All its original curvature and full receiving
gaps are retained. Its common growing-box exit has the same moment
proof as VSG: contacts keep x, velocity offsets are sublinear in R_j,
and the source/winner-error bounds control the position supremum.
Although a fixed-stage growth constant can depend on A,epsilon,a0,
the literal exit expectation tends to zero as j->infinity at these
fixed parameters. This is all that is needed; no uniform exit limit
as the parameters vary is asserted.

For every fixed alpha and positive working horizon t_*<=a0, the
classical limit consequently gives

    B_0(t_*)+B_1(t_*)<=C_1 t_*+C_2 t_*^(2/sigma)
                                     <=C_3 t_*      (PAF17)

when t_*<=1. All C_i here are structural. The true source is one-sided;
VSG needs no uniform absolute material derivative of G_i.

## 5. Sharp receiving separation and cancellation of the tiny age

Use a Galilean translation so x_0=c_0=0. Write

    p=|c_1|<=1,
    q=A|x_1-x_0+a0(c_1-c_0)|^(1/k),  p^N+q^N=1.

Then the physical gap satisfies

    A^k|x_1-x_0|<=q^k+A^k a0.                       (PAF18)

Fix a structural d_* in (0,1), to be chosen below, and suppose

    q^k+2A^k epsilon<=d_*^k.                        (PAF19)

Choose t_*=a0/2>0 and I=[t_*/2,t_*]. Use the VSG good-time event
with H=M=L=b=1 and winner-error threshold r=t_*. By (PAF17), its
failure probability after the classical limit is at most
C(t_*+sqrt(t_*)). Choose epsilon below a fixed structural small
constant so this is at most 1/2. The original sender contacts then
have |v|<=3, and its time mass satisfies m_I>=t_*/4.

On this event the synchronous identity and (PAF18) give

    A^k|X_1(t)-X_0(t)|
       <=q^k+A^k a0+2A^k t_*
       =q^k+2A^k a0<=d_*^k.                         (PAF20)

For the SAME physical receiver velocity u, the focused radius at
these two original positions is simply

    D=A|X_1(t)-X_0(t)|^(1/k)<=d_*.

With tau=a0-t in [0,epsilon], D<=1 gives

    F(D,tau)/F(1,a0)
       <=D^alpha(1+D^(-2sigma))^(beta/2)
       <=2^(beta/2)D^(alpha-sigma beta)
       <=2^(theta alpha/2)d_*^(kappa alpha).         (PAF21)

At D=0 use the continuous zero value. Combining the exact same-time
sharp modulus, G_i>=-c_b alpha, and the classical approximation gives

    h_(0,j)(t,X_0,u)+h_(1,j)(t,X_1,u)
       >=[1-2^(theta alpha/2)d_*^(kappa alpha)-2delta_j]/alpha
                                                        -2c_b. (PAF22)

VSG's full original receiving-curvature inequality, with a fixed
probability density eta in the unit velocity ball and |v|<=3, bounds
the time-integrated left side by C_4 t_*. Hence, after j->infinity,

    (t_*/4){[1-2^(theta alpha/2)d_*^(kappa alpha)]/alpha-2c_b}
                                                  <=C_4 t_*.
                                                               (PAF23)

Divide by the ACTUAL positive t_* before taking alpha small. The
result contains no lower bound on a0 and no factor 1/a0. Its left
brace tends to

    kappa log(1/d_*)-(theta/2)log 2-2c_b.            (PAF24)

Choose the structural d_* so this is greater than 4C_4+1. Then
(PAF23) is impossible for all sufficiently small alpha. This remains
valid if A,epsilon and the strictly positive selected a0 depend on
alpha: at each alpha they are fixed before j->infinity, t_* cancels
exactly, and the contradiction uses only the structural d_*.

## 6. The selection parameters and the exact remaining branch

FAN/QFA already give the selected-age estimate a0<epsilon under
C A^(-alpha)+C epsilon^(alpha/k)<2^(beta/2)-1. Their same geometric
interface, for a quotient at least the actual velocity seminorm, also
gives

    (alpha/N)q^N<=1-p^alpha
                    <=C A^(-alpha)+C epsilon^(alpha/k).         (PAF25)

For each fixed alpha these quantities can be made small enough to
force q^k<=d_*^k/2, while separately imposing
2A^k epsilon<=d_*^k/2 and the structural upper bound on epsilon.
There is no conflict in that parameter choice: choose A first and
then epsilon smaller. Thus (PAF19) is compatible with the geometric
selection estimates. Approximate maximizers must have their explicit
deficit included; it may not be declared zero relative to t_*.

The conditional conclusion is therefore precise: an exact FAN sharp
family satisfying (PAF2)--(PAF4), with the stated small spatial fraction,
cannot have a strictly positive selected age at small alpha. The
positive-age actual source and receiving comparison are complete under
those hypotheses. A positive lower age is not an additional missing
premise.

A selected age of ZERO is a different case. QFA/QAF show that shifting
a mixed pair to positive age has the linear normalized entrance debit
(A^k/k)q^(N-k)p cos(angle(xi,zeta)) per unit time. Its currently proved
bound is not structural. Neither this note nor VSG removes that debit.
Realizing the exact common sharp family and dealing with the zero-age
boundary remain the normalization obligations for the original target.
