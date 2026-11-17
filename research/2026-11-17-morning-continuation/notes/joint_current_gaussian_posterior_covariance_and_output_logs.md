# Actual Gaussian observations: a logarithmic posterior covariance floor

Date: 2026-11-17 UTC. Author: `/root/joint_current`.
Identifier: **GOL27**, version 1.
Status: auxiliary candidate; independent audit requested. No target
resolution or complete Gaussian observation clock is claimed.

This uses the actual GSN/GLG Gaussian product cohort. It does not
identify a Gaussian observation with a Student observation, nor a
killed receiver with a fresh product receiver. The original bit and
physical birth time remain unchanged.

## 1. Exact law, observation, and output weight

Use the full ambient-D natural row Q=q g(v+w)/g(v), with
g(v)=c exp(-a|v|^2), original increment-even structural q, and the
genuine constant-rate reset a_* eta(dv). The full small-jump drift
and all receiving tails are retained. Begin at a true product birth
with V distributed as eta, independent of its original records.
Birth positions need only be tight; no spatial moment is imposed.
Mix continuous birth times S before making the observation, and work
on a common physical-time interval for which every age is at least
tau_*>0 and at most H. The law is not killed after its birth.

The same proof applies to an actual predictable-row cohort, since
the estimates below are uniform over its histories. The reset is
the actual flagged channel; its receiver does not reveal or change I.

Let P:R^D->R^m have norm at most one. For fixed physical t observe

    Y=P X_t+epsilon Z,       Z~N(0,Id_m),
    0<epsilon<=epsilon_0,

with independent observation noise. Let rho_i(y) be the joint
density of Y and I=i, rho=rho_0+rho_1, pi_i=rho_i/rho, and E_y,
E_(i,y) their conditional expectations. All statements are for
outputs of positive relevant density. Put

    V_*=sup_(S<=u<=t)|V_u|,
    U=V_*^2+|Z|^2,
    M_i(y)=e+E_(i,y) exp(c_0 U),
    M(y)=sum_i pi_i(y)M_i(y)=e+E_y exp(c_0 U).
                                                        (GOL1)

Choose a fixed sufficiently small c_0>0. The exact GLG maximal
Gaussian estimate, with exponent below a, and independence of Z
give

    int rho(y) M(y)dy <=C_H.                    (GOL2)

The constants are uniform over epsilon, all allowed source anchors,
the original S mixture, and the actual structural row. We use no
deterministic-time exponent above a in GOL2. In particular M is
finite rho-almost everywhere, and M_i<=M/pi_i.

## 2. Covariance from a true recent last reset

There are structural c>0 and epsilon_0>0, depending also on the
fixed age buffer, such that for every A in R and b in R^D,

    E_(i,y)(A+b.V_t)^2
      >= [c epsilon/(1+log M_i(y))](A^2+|b|^2).
                                                        (GOL3)

This lower bound uses the actual post-reset continuation. In
particular, with mu_i=E_(i,y)V_t and Sigma_i=Cov_(i,y)(V_t),

    Sigma_i >= [c epsilon/(1+log M_i)]
                         (Id_D+mu_i mu_i^T).     (GOL4)

Here and below matrix inequalities mean quadratic-form inequalities.

### 2.1 Comparison of the same actual pre-reset spatial mass

Fix i,y and put ell_i=1+log M_i(y),
delta=c_1 epsilon/ell_i. Choose c_1,epsilon_0 so that
delta<=min(tau_*/2,delta_0), where delta_0 is the structural compact
post-reset time used below. For every s in [t-delta,t], put
D_s=P(X_t-X_s). On the actual original cohort,

    |D_s|<=delta V_*.

With k_epsilon the Gaussian density, its exact likelihood ratio is

    k_epsilon(y-PX_s)/k_epsilon(y-PX_t)
      =exp[-Z.D_s/epsilon-|D_s|^2/(2epsilon^2)].  (GOL5)

Under E_(i,y), the event U<=C_0 ell_i has probability at least
3/4 if C_0 is a sufficiently large structural constant. On this
event the exponent in GOL5 is bounded in absolute value by a
structural constant, because delta/epsilon=c_1/ell_i. Also

    |y-PX_s|/epsilon <=C_2 sqrt(ell_i).

Consequently the ACTUAL incoming spatial marginal at every such s
satisfies

    E[1_(I=i) k_epsilon(y-PX_s)
             1_(|y-PX_s|<=C_2 epsilon sqrt(ell_i))]
                                      >=c_2 rho_i(t,y). (GOL6)

The event U used to prove this lower bound can depend on the future;
it is only a device to bound the displayed incoming marginal. The
restriction actually inserted into the reset calculation in GOL6
depends solely on X_s, the fixed y, and deterministic ell_i(y).
No future-survival conditioning is placed on the reset law.

### 2.2 Fresh receiver and actual residual continuation

Disintegrate according to the last genuine reset in [t-delta,t].
Its exact density is a_* ds times the incoming history law, a fresh
eta(dv_0), and the actual residual continuation with no further reset,
with survival factor exp[-a_*(t-s)]. This is the usual last-reset
decomposition of the true constant-rate flag, not a renewal of I or S.

On v_0 in B_1, the residual law stopped upon leaving B_2 has uniformly
bounded drift and full quadratic bracket. Its compact pre-state
large-jump second moment is finite for the Gaussian ground, including
exit overshoots. Thus for 0<=t-s<=delta_0,

    int_(B_1) eta(dv_0)
       E_res[(A+b.V_t)^2; sup_(s<=u<=t)|V_u|<=2]
                                      >=c_3(A^2+|b|^2). (GOL7)

To verify this, the stopped increment second moment is O(t-s),
the exit probability is O(t-s), and
|A+b.V_t|^2>=(1/2)|A+b.v_0|^2-|b|^2|V_t-v_0|^2.
The integral of |A+b.v_0|^2 against eta restricted to B_1 is a
positive definite fixed quadratic form. Decreasing delta_0 absorbs
both errors. No differentiability of a stochastic flow is used.

On the event in GOL7, |P(X_t-X_s)|<=2delta. For the incoming states
in GOL6, the Gaussian likelihood at the actual endpoint is therefore
at least a structural multiple of its incoming likelihood: its log
ratio has magnitude at most
C delta sqrt(ell_i)/epsilon+C delta^2/epsilon^2<=C.
Apply GOL7 to the NONNEGATIVE quadratic loss, then integrate the
actual last-reset measure and GOL6 over an interval of length delta.
This gives

    E[1_(I=i) k_epsilon(y-PX_t)(A+b.V_t)^2]
                         >=c delta rho_i(t,y)(A^2+|b|^2),

which is GOL3. Minimizing the left-hand side in A proves GOL4.

## 3. Mixture floor and original binary affine coefficients

Let W=sum_i pi_i Sigma_i be the within-color covariance. Select,
for each y, a color i with pi_i>=1/2. Since M_i<=2M, GOL4 yields

    W(y) >= [c epsilon/(1+log(2M(y)))] Id_D.       (GOL8)

This is only a proofwise choice; the observation is not told that
color, and no posterior is refitted on a revealed color.

Let the full-V affine fit of the ORIGINAL I at output y be

    F_y(V)=p+b.(V-mu),
    e=I-F_y(V),       R_y=E_y e^2,
    p=pi_1,          r=p(1-p),
    Delta=mu_1-mu_0,
    tau=1-b.Delta.

The exact two-color affine algebra gives

    0<=tau<=1,  R_y=r tau,
    e=tau(I-p)-b.(V-mu_I),
    b^T W b=r tau(1-tau)<=R_y.                  (GOL9)

Therefore

    |b(y)|^2 <=C epsilon^-1[1+log(2M(y))]R_y.     (GOL10)

The conditional exponential bound also gives, for every fixed q>0,

    E_y |V_t|^q <=C_q[1+log M(y)]^(q/2),
    E_y |V_t-mu_I|^q <=C_q[1+log M(y)]^(q/2)
                         for q>=1.              (GOL11)

For the second estimate, conditional Jensen inside each original
color and then summation control the color means. There is no
inverse small-color probability in this summed estimate.

Combining GOL9--11 gives the actual conditional fourth-residual bound

    E_y e^4
      <=C R_y+C epsilon^-2 R_y^2[1+log(2M(y))]^4. (GOL12)

The binary part uses tau^4 E_y(I-p)^4<=r tau=R_y. The slope part
uses |b|^4 E_y|V-mu_I|^4 and GOL10. Thus this inequality remains
valid when one color is rare; no bounded affine residual is assumed.

## 4. Integrated logarithmic pressure bound

The same conditional affine Bessel estimate used in PJD applies to
the projected transport tensor H=E_y[e(PA) tensor A], A=V-mu:

    calP_y=|H Sigma^-1/2|^2,  Sigma=Cov_y(V).

Split e as in GOL9. For the binary part, Bessel and the color
conditional exponential moments give

    calP_y^(binary)
      <=C tau^2 r [1+log(M(y)/r)]
      <=C R_y[1+log(M(y)/R_y)].                 (GOL13)

For clarity, E_(i,y)|V|^2<=C[1+log(M/pi_i)], while the binary
variance weights are r times the opposite color probabilities.
Their weighted logarithms are at most log(1/r). Since R_y<=r,
the last inequality follows. Mean-centering changes only C.

For the slope part the same Bessel estimate and GOL11 give

    calP_y^(slope)
      <=C |b|^2[1+log M]^2
      <=C epsilon^-1 R_y[1+log(2M)]^3.          (GOL14)

Let R=int rho R_y. Since 0<=R_y<=1/4 and int rho M<=C_H,
the elementary weighted exponential-tail estimate implies

    int rho R_y[1+log M]^k
                <=C_k R[1+log(C_H/R)]^k,       (GOL15)

for each fixed k>=1. One proof splits at log M=log(C_H/R), then
integrates the tail bound int_(log M>s)rho<=C_H exp(-s).
Jensen's entropy bound also gives
int rho R_y log(1/R_y)<=R log(1/R), up to a structural constant.
Therefore the complete projected pressure satisfies

    calP <=C(1+epsilon^-1) R[1+log(C_H/R)]^3.    (GOL16)

Likewise GOL12 integrates to

    E e^4 <=C R+C epsilon^-2 R[1+log(C_H/R)]^4.  (GOL17)

These are actual ordinary-prior estimates for Gaussian observations.
They contain no Student observation tail factor. Their constants
may depend on the fixed Gaussian ground and age buffer, but not
on the source anchor or an individual row regularity norm.

## 5. Scope of the gain and the remaining joint force term

For a Gaussian observation heat parameter, the exact refitted affine
noise derivative is a nonnegative gradient energy. Unlike a Student
scale derivative, its basic formula has no tail-margin multiple of R.
GOL16 therefore supplies a possible pressure input for that different
observation ledger. It is not by itself a closing clock: its cubic
logarithmic loss is not an Osgood modulus at zero, and the Gaussian
physical affine force must still be handled jointly.

The exact physical collision identity at fixed output is

    -partial_t R|collision=2 b.partial_t c-b^T(partial_t Sigma)b,
    c=E_y[(I-p)(V-mu)],

with collision derivatives taken before conditioning/refitting
changes in the physical transport part. Its equivalent full form is
2 E_y[e b.m]-E_y[b^T Gamma b]. Treating these two terms separately
through the GAC sector K leaves the genuine weight E[e^2 K].
GOL2 alone does not bound it linearly by R with a uniform coefficient.
The deterministic-time GEL endpoint exponent below 2a helps its
integrability, but no cancellation of the covariance evolution has
yet been established here.

The next executable action is to retain that covariance derivative
inside a joint Gaussian risk/feature observable. The logarithmic
posterior floor is a verified candidate input, not a solution of the
unrestricted Holder target.

## Exact supporting notes

- GSN27, `joint_current_gaussian_source_ground_and_native_moment_chain.md`,
  blob `52f55be84a1069fdd195627714488a30d665ca57`.
- GLG27, `root_localized_reciprocal_ground_change_and_gaussian_path_tails.md`,
  blob `6b1c9bd46e05b4bc651b473158e90b86c73b57b8`.
- GAC27, `joint_current_gaussian_affine_matrix_sector_and_weighted_clock.md`,
  blob `c5ed7b56f27c1e7e12edbe338dce85758e9c38df`.
- GEL27 v2, `joint_current_gaussian_endpoint_upgrade_and_linear_affine_clock.md`,
  blob `486f6907661add1641c6785cfb8a856c9f8c3af7`.
- PJD27, `audit_pressure_two_color_damping_and_paid_noise_schedule.md`,
  blob `7c4456fac3bac84b92c570fd5897ce467114bdbb`, for the conditional
  affine Bessel pressure split, whose Gaussian output weights are
  recomputed above.
