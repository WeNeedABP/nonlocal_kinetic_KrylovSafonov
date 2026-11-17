# Repeated actual stable cohorts defeat a mass-power receiving bound

Date: 2026-11-17 UTC. Author: `/root/receiving_exit`.
Identifier: **RAC28**, version 1.
Status: proposed complete counterexample to a generic entropy-debit
estimate; independent audit requested. The process has one fixed
constant full even stable row and one fixed balanced compact initial
prior. Only its declared adapted stop varies with N. This is NOT a
native gray-stop counterexample and does not refute the Holder target.

The proposed estimate being tested is that the sum of actual
unregularized degree-one power-entropy receiving debits, after
terminal-horizon averaging, is bounded by C times the p-th power
of the TOTAL removed mass. That estimate is false without a further
restriction on the stopping mechanism or a combined signed-current
cancellation. It is false even when the total removed mass tends
to zero, every removal is used only once, all actual receivers are
retained, and the covariance is the genuine kinetic Gaussian.

## 1. One fixed full-stable kinetic law and initial prior

Fix d=1 and any sigma in (0,1), for example sigma=1/2. Let L_t be
the symmetric stable Levy process with Levy measure

    nu(dw)=|w|^(-1-sigma)dw.

Use the ONE common process

    V_t=V_0+L_t,
    X_t=X_0+t V_0+integral_0^t L_s ds.                  (RAC1)

Thus X'=V, the canonical symmetric-truncation velocity drift is
zero, and the original row is exactly q=1 at every state, time,
color and mark. All marks remain present. There is no controlled
change of law or separate continuation for different populations.

Fix a small structural horizon H>0. Choose smooth compact phase
densities rho_0,rho_1, each with mass 1/2. Let rho_0 be bounded
below on a large enough x interval about zero and on a v interval
about zero, and supported in |v|<1/2. Let rho_1 be bounded below
on a similarly large x interval and on a v interval about 2,
and supported in 7/4<v<9/4. The x intervals may be fixed, for
example with a plateau on [-4,4], so that bounded free transport
over [0,H] stays inside the initial plateaus when used below.
The immutable bit I is the original component index. Its two
probabilities are exactly 1/2, and all initial supports are fixed
compact sets independent of N.

For either initial density, the original phase density at time t
has the direct representation obtained by conditioning on L:
the initial phase is transported by a determinant-one shear and
then translated by the noise. Consequently

    ||rho_i(t)||_infinity <= ||rho_i||_infinity.          (RAC2)

The same fact holds for the velocity marginal and its initial
L-infinity bound. No transition-density theorem is needed.

A fixed small-noise event has positive probability uniformly over
t<=H. One elementary proof splits the Levy process into marks
larger than a small fixed cutoff and its remaining compensated
martingale. No large mark has positive probability; the small
martingale has finite variance and is bounded with positive
probability by Doob's inequality after taking the cutoff small.
Increment evenness makes the deterministic compensation zero.
It follows from the initial plateaus that the original color-zero
phase density is bounded below on one fixed phase box about
(x,v)=(0,0), uniformly over [0,H].                        (RAC3)

## 2. A single adapted stop for every observation horizon

For every sufficiently large integer N choose

    1/log N <= eta_N <= 2/log N,
    I_N=(-eta_N,eta_N).                                 (RAC4)

The level can be chosen so that neither boundary is hit by V on
[0,H], almost surely. Here is a self-contained reason. Since
sigma<1, every sample velocity path has finite variation and is
the sum of its jumps, with no continuous variation. The range of
any such real path has Lebesgue measure zero. Indeed retain
finitely many jumps so that the total variation of the remaining
jumps is less than epsilon. Partition time at the retained jumps.
On each intervening interval the range is contained in an interval
of length at most the remaining variation there. Their total
length is at most epsilon; the finitely many endpoints do not
affect Lebesgue measure. Let epsilon tend to zero. Fubini now
shows that almost every deterministic positive eta avoids both
levels +eta and -eta for the random path. Select eta_N from the
interval in RAC4 with this property.

For paths initially in the support of rho_1, let tau_N be the
first entry into I_N. Since the boundary levels are never hit,
any finite tau_N is a true velocity jump into the open interval.
Let the actual removal time be

    tau_N^grid = min{j/N : j/N >= tau_N},                (RAC5)

with no removal if the first entry occurs after the retained
horizon. Initial color-zero paths are not removed. Equivalently,
the stop is declared for the initial-velocity class V_0>1, so it
does not change the common row or invoke a new color-dependent
generator. The stop is adapted and is fixed BEFORE choosing T.
It is the same stop for all Gaussian observation horizons.

At the grid point the path is removed at its TRUE present phase,
after its actual evolution between entry and deletion. It is not
put back at its entry phase or its pre-jump phase. The process in
RAC1 continues beyond the stop; the alive law is its literal
finite submeasure. The grid removals are time atoms but are not
physical phase jumps at deterministic times.

## 3. The total removal mass tends to zero

Let K_N be the total actual removed mass through H. It is at most
the probability, under the original color-one submeasure, of
entering I_N by H. Every first entry is a jump from outside to
inside. By the actual Levy compensator, it is bounded by the
expected number of all such entering jumps under the ORIGINAL
law. The velocity marginal density has a uniform bound M from
RAC2, so

    K_N <= H M integral_(u in I_N) integral_(v outside I_N)
                                    |u-v|^(-1-sigma)dv du
        = H M [2(2eta_N)^(1-sigma)/(sigma(1-sigma))].      (RAC6)

Hence K_N<=C eta_N^(1-sigma) tends to zero. This estimate uses
the full original receiving measure. It is not an estimate on a
new reset law or a normalized descendant population.

## 4. Every grid interval has an actual fresh receiving cohort

Let mu_1^D(t) be the original color-one law killed IMMEDIATELY at
tau_N, only for the purpose of describing first-entry sources.
Its mass is not normalized. It has a phase density bounded below
on a fixed source box

    S = {x in a fixed interval about zero,
                       v in a fixed interval about 2},

uniformly in N and t<=H. To verify this, use the same fixed
small-noise event as in RAC3. Every path realizing a final point
in S then has its initial point inside the positive rho_1 plateau
and its velocity remains, throughout the strip, in an interval
strictly above 1. It has not entered I_N. The determinant-one
initial-to-final map therefore gives the stated density lower
bound, with no conditioning on future survival.             (RAC7)

Consider the restricted actual jumps from S to a receiving
velocity |v|<3eta_N/4. Their source and receiver velocities differ
by a fixed nonzero amount. The full stable kernel has a uniform
positive lower bound on these marks. The Levy compensation
formula and RAC7 show that these TRUE first-entry jumps have
receiving measure at least

    c ds dx dv on U_x times {|v|<3eta_N/4},             (RAC8)

where U_x is one fixed x interval. No other part of the first-entry
measure is discarded from the actual law; RAC8 is only a lower
submeasure used in the estimate.

Set t_j=j/N. Before removal at t_j, every path whose first entry
lies in (t_(j-1),t_j] is still alive. Let nu_j^N be that actual
cohort's phase measure at t_j. The strong Markov property of
the ONE process RAC1 gives its literal first-entry Duhamel
representation, including all entry types. The contribution of
RAC8 is evolved for age at most 1/N by the same full process.

Uniformly over that short age, the probability that the velocity
increment has magnitude at most eta_N/8 tends to one. The
elementary stable maximal bound is C/(N eta_N^sigma); it tends
to zero by RAC4. The associated position increment is also small.
The determinant-one shear/translation formula applied to the
positive receiving density in RAC8 therefore yields, on a
slightly smaller fixed x interval,

    d nu_j^N/(dx dv) >= c/N
                   for |v|<eta_N/2.                    (RAC9)

Only a positive absolutely continuous PART of nu_j^N is asserted
in RAC9; any other parts remain present. This lower bound holds
for all t_j in a fixed interior subinterval of [0,H].

The exact alive color measures at the deletion atom satisfy

    mu_1^N(t_j-)=mu_1^D(t_j)+nu_j^N,
    mu_1^N(t_j+)=mu_1^D(t_j),
    mu_0^N(t_j-)=mu_0^N(t_j+)=mu_0(t_j).               (RAC10)

In particular, after the deletion the entire alive color-one
measure is supported in |v|>=eta_N. Each path is deleted only
once. No cohort is reused or reweighted.

## 5. Genuine kinetic Gaussian observations isolate each cohort

Use the actual covariance C_(s,T) of GEC27/SGC27 with fixed
positive structural amplitude. In physical coordinates at time s,
its velocity scale is R=(T-s)^(1/sigma), its position scale is
R^(1+sigma), and its normalized covariance is a fixed positive
matrix. In particular

    det(C_(s,T))^(-1/2) <= C R^(-2-sigma),
    g_C(y-z) <= C R^(-2-sigma)
                  exp[-c |y_v-z_v|^2/R^2].             (RAC11)

Choose a sufficiently large FIXED A and put

    R_N=eta_N/(A log N)^(1/2),
    r_N=R_N^sigma.                                     (RAC12)

For horizons with r_N<=T-t_j<=2r_N, work on the output box

    U_N={y_x in a fixed smaller x interval,
                              |y_v|<eta_N/4}.

RAC3, RAC9 and Gaussian concentration give, uniformly on U_N,

    c<=P_0^N(t_j,T,y)<=C,
    P_1^N(t_j-,T,y)>=c/N.                              (RAC13)

The small position Gaussian scale causes no problem: both source
density lower bounds hold on a FIXED x neighborhood of the output
interval. The velocity Gaussian scale is smaller than eta_N by
the factor (A log N)^(1/2).

After the deletion, RAC10 and RAC11 instead give

    P_1^N(t_j+,T,y)
       <=C R^(-2-sigma) exp[-c eta_N^2/R^2]
       <=N^(-3)                                        (RAC14)

for all sufficiently large N after choosing A large enough.
The determinant prefactor is only a fixed power of log N.
All constants are uniform over the displayed horizon band and
the retained grid times. The same ordinary Gaussian copy is used
on both sides of each atom.

## 6. Exact atomic entropy debits and their horizon average

Fix any p in (0,1/2]. For the ORIGINAL immutable colors define

    E_p(s,T)=integral (P_0+P_1)^(1-2p) P_0^p P_1^p.

Let D_(j,p)^T be its EXACT loss at the removal atom t_j:

    D_(j,p)^T=E_p(t_j-,T)-E_p(t_j+,T).                 (RAC15)

This is the true secant debit along the removed color-one density.
The two first variations are nonnegative for p<=1/2, so the
integrand of this difference is nonnegative everywhere. On U_N,
RAC13 gives a pre-removal integrand at least c N^(-p): use
P_0>=c, P_1>=c/N and the nonnegative exponent 1-2p.
RAC14 and the upper bound for P_0 give a post-removal integrand
at most C N^(-3p). Since p is fixed and |U_N| is comparable to
eta_N, it follows that

    D_(j,p)^T >= c_p eta_N N^(-p)
          whenever r_N<=T-t_j<=2r_N.                  (RAC16)

No derivative at a zero color density is being used. All Gaussian
densities are positive, and the exact finite atom is used rather
than a final-posterior substitution.

Fix 0<T_a<T_b<H inside the source interval. There are at least
cN grid times t_j for which [t_j+r_N,t_j+2r_N] is contained in
[T_a,T_b]. Tonelli and RAC16 therefore imply

    integral_(T_a)^(T_b) sum_(t_j<T) D_(j,p)^T dT
       >=c_p N^(1-p) eta_N r_N
       =c_p N^(1-p) eta_N^(1+sigma)
                                      (A log N)^(-sigma/2).
                                                               (RAC17)

With eta_N comparable to 1/log N, the right side tends to
INFINITY. At the same time RAC6 gives K_N->0. In particular

    [integral_T sum_j D_(j,p)^T dT]/K_N^p ->infinity.     (RAC18)

The same conclusion holds with an additional integrating weight
(T-t_j)^(-gamma), for any fixed gamma>=0: on the selected bands
that factor only increases the lower bound, up to a fixed
structural factor when the horizon units are rescaled. In
particular gamma=p Gamma<1 does not repair a mass-power bound
for this receiving debit.

## 7. What the counterexample does and does not rule out

The process and its initial prior are fixed across N. The row is
constant, full stable, symmetric, and independent of the original
bit. The initial color masses are balanced and their phase
supports are compact. Every N uses one actual adapted stop,
independent of T, and one actual receiving measure. The post-entry
cohorts evolve by the SAME original full law until their literal
grid receivers. Thus a generic nonlinear Duhamel/concavity
argument cannot bound the SUM of these actual entropy receiving
debits by C K_N^p.

The mechanism is repeated replenishment. The same ordinary
color-zero population mixes with a fresh tiny color-one cohort
on each interval. A fresh density of size 1/N costs entropy of
order N^(-p), after which that cohort is removed. Concavity does
not turn this temporal sum into the p-th power of its total
removed mass. The positive physical entropy current replenishes
the lost entropy between deletions and must be retained if a
combined signed estimate is proposed.

The stopping rule here is a DELAYED first-entry rule, not the
native immediate gray/box stop arising from the sharp field.
The example supplies no classical almost-binary harmonic field
with the CPB native budgets. It therefore does not refute a
bound proved specifically for that native stop or a cancellation
using its simultaneous physical source. It also does not refute
the target Holder estimate; the underlying constant-row equation
is in a known regular class.

The exact remaining possibility is a native first-passage or
combined signed-current theorem that excludes this cohort
replenishment mechanism. It cannot be replaced by total removed
mass, endpoint entropy continuity, or an unproved nonlinear
aggregation of separate receiving debits.

## Provenance and audit points

The construction and all density/scale estimates above are
derived directly from the fixed additive stable process, initial
densities, the actual Levy compensator, and the Gaussian covariance
scaling. GEC27 v1, blob
`7adf0764a24d1fc4ee58d9aa92308c91dd8d2b50`, supplies only the
same covariance convention and the exact time-atomic debit
interpretation. No density theorem for a variable row is invoked.

The audit should check: the generic deterministic boundary choice;
the one-stop, one-prior decomposition RAC10; the true selected
entry source and its same-law descendant lower bound; the Gaussian
leakage estimate; and the distinction between summed receiving
debits and a combined physical-minus-removal current.

Fixed window: 2026-11-17 20:39:15--2026-11-18 04:39:15 UTC.
