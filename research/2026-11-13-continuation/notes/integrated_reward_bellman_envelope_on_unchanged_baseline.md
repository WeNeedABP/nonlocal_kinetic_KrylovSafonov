# Integrated-reward Bellman envelopes on one unchanged baseline law

Date: 2026-11-13 UTC. Author: /root.
Abbreviation: IRB. Version 1.
Status: CANDIDATE AUXILIARY THEOREM; independent audit requested.
The exact target in docs/research/TARGET.md remains unresolved.

## 1. Purpose and precise inputs

MBA constructs a smooth finite-activity baseline qhat, a classical
backward value and a later controlled law paying that value's curvature.
Here an integrated reward and a finite-cutoff Bellman value instead pay
curvature on the UNCHANGED qhat baseline. The inner control cutoff can
then tend to zero at a fixed original classical index.

Use T=partial_t+v dot grad_x, nu(dw)=|w|^(-d-sigma)dw, 0<sigma<2, and
L_q u=(1/2)int delta_w^2 u q(t,z,w)nu(dw). Fix H>0 and
0<T0<T1<T2<H. All processes use X'=V.

Fix the original classical index j and MBA's baseline qhat:
qhat=q0=lambda/2 on |w|<rho, and

    qhat=q0+c(t,z,w),   c>=0,   c=0 on |w|<rho.          (IRB1)

The finite-activity c is even, bounded, and has bounded phase/time
derivatives of every order. The row is globally bounded above by a
structural constant. rho and those derivative bounds may depend on j.

Choose eta=lambda/8 as in MBA. Every actual common predictable even
control b with |b|<=eta has the original W native package, provided it
has an actual realization and stays in the one original perturbation
margin. In this note each control is zero below a positive cutoff,
so its actual realization is explicit. The control may use the
phase/noise history and observed initial state but never the hidden
initial tag I. It has the same rule for both colors.

The common initial tagged distribution and its native data are those
of MBA/CPB. The spatial decoder

    theta0(t,x)=int r(v) clip(W_j(t,x,v))dv

is the SAME function for every admissible controlled law. Here r is
MBA's fixed normalized Student receiver. The even receiving identity,
clipping and maximal-moment truncation give, uniformly over these laws,

    E_b int_0^H |theta0(t,X_t)-I|dt <= C D_W^kappa,
    kappa=beta/(d+sigma+beta),                            (IRB2)

where D_W is a nonnegative bound for alpha+e_W and all inherited
classical/true-exit errors. The original exit error is included;
the actual process itself is continued globally. This uniform
predictable-control form follows from MBA's POINTWISE W inequality,
the even upper-row maximal estimates and the explicit construction
below. No old occupation is transferred to a new law.

Choose a nonnegative smooth a supported in (T1,T2), with int a=1.
At this fixed j, theta0 is globally Lipschitz in (t,x). A positive
space-time mollifier gives one smooth 0<=theta<=1, with bounded
derivatives, uniformly close to theta0 on the whole strip.
Consequently the reward

    Y_b=int_0^H a(t)theta(t,X_t)dt in [0,1]

satisfies on EVERY admissible law

    E_b |Y_b-I| <= D,                                   (IRB3)

where D=C D_W^kappa+e_theta and the constants depend only on fixed
horizons and structural data. theta, a and D do not depend on b.
For a bit I, the absolute error of this convex time average is
the time average of the absolute errors.

Exact inherited source: MBA v1,
notes/smooth_finite_activity_baseline_and_simultaneous_adjoint_work.md,
Git blob 8a54c4ffc99ad05eb74a10a4a251311700104f64.
Its CPB/PFA sources and full-tail assumptions are retained. IRB is a
new construction from those explicitly supplied inputs, not a claim
that arbitrary compact product laws satisfy IRB2.

## 2. Finite-cutoff nonlinear construction

Let r0(w)=min(|w|^2,1), 0<delta<rho and 0<epsilon<=1. Define

    J_(delta,epsilon)F
      =(eta/2)int_(|w|>=delta)
          [sqrt((delta_w^2 F)^2+epsilon^2 r0(w)^2)
                         -epsilon r0(w)]nu(dw).         (IRB4)

There is a bounded classical solution V=V_(delta,epsilon) of

    (T+L_qhat)V+J_(delta,epsilon)V=-a(t)theta(t,x),
    V(H,z)=0.                                          (IRB5)

At each fixed delta,epsilon it has bounded phase derivatives of
every order and a locally continuous time derivative. These
derivative norms need not be uniform in delta or j.

Here is a direct construction. Use the constant q0 kinetic semigroup
S from MBA. The remaining baseline operator B_t has finite mark
mass and bounded phase/time derivatives. The nonlinear J has finite
mark mass for delta>0, is globally Lipschitz in the supremum norm,
and maps smooth bounded phase functions to smooth bounded phase
functions. Solve

    V(t)=int_t^H S_(s-t)
         [B_s V(s)+J_(delta,epsilon)V(s)+a(s)theta(s)]ds. (IRB6)

Picard iteration on sufficiently short time strips converges in
the supremum norm; the finite Lipschitz bound extends the bounded
solution across the whole finite interval.

For completeness, regularity does not require a global C0 theorem.
The highest phase derivative of order k in a derivative of J is
a bounded coefficient times delta_w^2(partial^k V); all other
terms contain derivatives of V of order strictly below k.
For fixed delta,epsilon the scalar square-root derivatives are
bounded because epsilon r0(w) has a positive floor on the mark
domain. The finite mark integral therefore gives, inductively,
a linear integral/Gronwall bound for each highest derivative,
with lower-order terms already bounded. The product rule treats B
in the same way. The kinetic semigroup mixes x/v derivatives by
a bounded finite triangular matrix on each fixed strip.
One can first iterate in C_b^k on a short strip and extend these
bounds; uniqueness in the supremum norm identifies the solutions
for different k.

The local generator argument MBA18--20 applies to IRB6: integrated
stable flight has a p-moment o(h) for
sigma/(1+sigma)<p<min(1,sigma), while the velocity generator has the
centered C_b^2 majorant. Thus (IRB5) holds pointwise without assuming
a first stable velocity moment or global strong continuity on C_b^k.

## 3. Exact control representation and range

For a scalar d and c0=epsilon r0(w), convex duality gives

    eta[sqrt(d^2+c0^2)-c0]
      =sup_(|b|<=eta)
           {b d-c0[eta-sqrt(eta^2-b^2)]}.              (IRB7)

For an admissible b vanishing on |w|<delta, set

    pen_epsilon(b)
      =(epsilon/2)int_(|w|>=delta)
          r0(w)[eta-sqrt(eta^2-b(t,w)^2)]nu(dw).        (IRB8)

This is nonnegative and at most C eta epsilon, uniformly in delta.
The optimizing common even feedback is

    b*(t,z,w)=eta 1_(|w|>=delta)
       delta_w^2 V /
           sqrt((delta_w^2 V)^2+epsilon^2 r0(w)^2).     (IRB9)

It is phase continuous and uses no tag.

For every fixed delta these actual laws can be realized by additive
q0 small jumps below delta and a dominating finite proposal clock for
ALL marks above delta, with their actual positive row qhat+b.
Evenness gives zero symmetric-truncation drift. This construction
also permits bounded predictable controls based on the common noise
history: their acceptance probabilities are predictable. All full
receiving marks and later proposals remain in the process.

The pointwise Bellman identity and localized jump formula imply

    V(t,z)=sup_b E_(b;t,z)
       int_t^H [a(s)theta(s,X_s)-pen_epsilon(b_s)]ds.   (IRB10)

Indeed IRB7 makes V a supersolution for every controlled generator
with the displayed penalty, and equality holds for IRB9. Bounded
localization, the finite penalty and the fixed-delta classical
generator justify passage to the actual full process. This is
verification, not an assumed regularity theorem for a control value.
The constant control b=0 is admissible with zero penalty. Hence

    0<=V(t,z)<=A(t):=int_t^H a(s)ds<=1                 (IRB11)

at every phase point and every receiving or exit state.

Under the optimal law from the unchanged initial tagged distribution,
conditional expectation and IRB3 give

    E |V(0,Z_0)-I| <= D+C epsilon.                     (IRB12)

The common controlled transition uses the observed initial state and
fresh noise, not I; conditional Jensen therefore applies. The
subtracted nonnegative penalty costs at most C epsilon.

## 4. Curvature is paid on the unchanged baseline

Let E_0 denote the ONE fixed qhat baseline law from that original
tagged initial distribution. Apply IRB5 to this law itself:

    E_0 int_0^H J_(delta,epsilon)V(t,Z_t)dt
       =E V(0,Z_0)-E_0 Y_0
       <=2D+C epsilon.                                (IRB13)

The integrand is nonnegative. This equality is global; no test is
evaluated on a copied receiver and charged to another occupation.
The original W exit errors have already entered D through IRB2.

Since sqrt(d^2+c0^2)-c0>=|d|-c0 and int r0 nu<infinity,

    E_0 int_0^H int_(|w|>=delta)
                     |delta_w^2 V(t,Z_t)|nu(dw)dt
        <=C_eta(D+epsilon).                           (IRB14)

The crucial distinction from a sign-controlled linear adjoint is
that the law on the left is qhat for EVERY delta and epsilon.

Before the reward support, for t<=T1, the baseline process
V(t,Z_t) has drift -J_(delta,epsilon)V dt. Therefore

    sup_(t<=T1) E_0 |V(t,Z_t)-I| <=C(D+epsilon),
    E_0 TV(B^V;[0,T1]) <=C(D+epsilon),
    E_0 [M^V]_(T1) <=C(D+epsilon).                    (IRB15)

The first follows from binary affinity and the decreasing drift.
For the bracket, use 0<=V<=1 and the bounded square identity, with
the initial deficit IRB12 and IRB13. The complete actual jump bracket,
including the full large-mark tail, is retained. No original-box
stopping is needed for this globally bounded classical test.

## 5. Uniform continuity at fixed j, independent of the control cutoff

Only the j-dependence is allowed here. There is a phase Lipschitz
constant C_j, independent of delta and epsilon<=1, such that

    |V_(delta,epsilon)(t,z)-V_(delta,epsilon)(t,z')|
                     <=C_j |z-z'|.                   (IRB16)

A direct coupling proves this from the verified value formula.
Fix any predictable control used for the first initial state and
copy that SAME predictable control/noise history to the second
state. Use the same noise with row q0+b(t,w) for both processes.
This row is positive and independent of the respective state once
the copied predictable control is fixed. Its even compensated
jumps can be realized simultaneously. The residual c in IRB1 has
only finite activity. Couple its dominating proposals and marks,
accepting at the respective actual states.

Until the first unmatched residual proposal, exactly

    Delta V_s=Delta v,
    Delta X_s=Delta x+(s-t)Delta v.

The full integrated phase derivative of c is finite at fixed j:

    sup_(t,z) int_(|w|>=rho) |grad_z c(t,z,w)|nu(dw)<infinity.

Thus the probability of an unmatched residual proposal before H is
at most C_j |z-z'|. Before that event the spatial rewards differ by
at most their fixed Lipschitz constant times the displayed phase
difference; after it their total difference is bounded by 1.
The copied control penalties are IDENTICAL on both paths and cancel.
Taking the supremum over policies in each direction yields IRB16.

The copied controls are admissible predictable controls in an
enlarged common noise filtration. Their actual finite-cutoff
construction was supplied above. This argument would not be
justified if the input native estimates had only been asserted
for a restricted unspecified Markov selection. Here the W
inequality is pointwise and the row/moment bounds hold for each
constructed predictable law.

The dynamic programming identity furnished by the same verification
also gives a local time modulus uniform in delta,epsilon. On a
short interval, the reward and penalty cost at most C h. For
0<p<min(1,sigma), the even structural row estimates give

    E sup_(r<=h)|V_r-V_0|^p<=C h^(p/sigma).

For example, split marks at h^(1/sigma), use the compensated small
part's quadratic maximal estimate, and the p-subadditivity of the
large jump sum. The position increment is bounded by
h times the velocity maximum. Combining this with IRB16 and
boundedness of the value gives equicontinuity in time on each
compact phase set. No first velocity moment is used.

## 6. Removing the control cutoff on that same law

Take delta_n decreasing to zero and epsilon_n decreasing to zero,
with qhat, j, theta and a held FIXED. The control representation
shows that V_n is nondecreasing: the admissible controls enlarge
when delta decreases (extend an old control by zero), and the
nonnegative penalty decreases when epsilon decreases.

By IRB11 and the equicontinuity just proved, V_n converges locally
uniformly on the closed time strip and phase space to a continuous
V_infinity in [0,A(t)], globally phase Lipschitz with the fixed C_j.
There is no assertion that C_j stays bounded in the native j-limit.

Apply Fatou on the unchanged measure
dt Law_qhat(Z_t)(dz) nu(dw). For every nonzero w,
the cutoff indicators eventually equal one and the centered
increments converge. Thus

    E_0 int_0^H int |delta_w^2 V_infinity(t,Z_t)|nu(dw)dt
                         <=C_eta D.                    (IRB17)

On [0,T1] the actual jump-energy bound similarly survives:

    E_0 int_0^(T1) int
       |V_infinity(t,X_t,V_t+w)-V_infinity(t,X_t,V_t)|^2
                              qhat(t,Z_t,w)nu(dw)dt
                         <=C D.                        (IRB18)

This is a full-mark statement; no small-mark derivative norm
was assumed uniform while delta vanished.

The baseline near-bit error also passes to the limit by bounded
convergence. The process V_infinity(t,Z_t) on [0,T1] is a bounded
supermartingale: apply the conditional supermartingale inequality
for V_n at fixed deterministic times and pass by bounded convergence.
Its continuous-in-time/phase composition with the cadlag state gives
the usual right-continuous version. Consequently

    sup_(t<=T1)E_0|V_infinity(t,Z_t)-I|<=C D.             (IRB19)

One may take its ordinary Doob–Meyer decomposition after the usual
filtration completion. This note does NOT identify a pointwise
classical transport derivative of V_infinity. In particular an
uncontrolled small-core Hessian of V_n is not hidden in IRB17.

## 7. What this does and does not settle

IRB constructs a globally bounded Bellman envelope with full
centered curvature, full jump energy and small bit error on one
unchanged smooth baseline occupation. Its finite-cutoff classical
approximants and their exact nonlinear equations are supplied,
and the control cutoff disappears by a same-law limit.

The baseline qhat still depends on W_j's own small-core scale rho
and smooth finite-activity remainder. The fixed-j continuity
constants need not be uniform in rho, j or the native sharp
parameter. No baseline occupation lower bound is gained for free.
The final envelope has an integrated future spatial reward, not a
newly asserted classical spatial terminal-value solution for the
unmodified rough row.

The remaining next test is to use the nonnegative Bellman loss,
or the paired upper/lower values, to obtain a receiving/communication
estimate uniform in the original baseline cutoff. A source trace,
actual spatial occupation uniform integrability or admissible full
heterogeneous-current envelope remains unproved. IRB alone is not
a resolution of the target and does not enlarge the original
pointwise perturbation margin.
