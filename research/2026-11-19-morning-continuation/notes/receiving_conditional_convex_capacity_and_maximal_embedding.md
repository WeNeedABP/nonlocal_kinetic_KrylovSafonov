# Conditional convex capacity and a maximal embedding on the actual law

Date: 19 November 2026 UTC. Author: `/root/receiving`.
Identifier: **CCP32**, version 1.
Status: proved actual-law conditional resource and maximal embedding.
Independent audit requested. No stopping-time posterior fine estimate
or native endpoint closure is asserted.

Read completely: ZDH32,
`native_zero_birth_drift_preserving_exponential_history.md`,
`5fcd0ff1ad0dec78abb7b96852d4e9f9d7622c78`, its independent audit
`f0bdedf6d0fd5249df991880470d19b92fd414cc`; ETC32,
`root_comparison_of_exponential_testing_capacities.md`; and BCT32,
`receiving_capacity_borrowing_complete_current_tradeoff.md`,
`05cbe7f86b3c8ac91f23be57d4ab0b609589c82d`. The maintained approach
index and the relevant November 18--19 notes were searched for this
conditional/maximal formulation. No claim of exhaustive archive novelty
is made.

## 1. One actual law, a stopped bounded sum, and its increasing capacity

Fix a classical stage, alpha, a testing parameter theta>0, and ONE
already constructed ODP/ZDH law. Its actual row and full filtration
are retained, including the original immutable label, proposal noises,
and honest source-box stop tau. Changing theta below never changes
this law or supplies a new feedback gain.

Write `h_i=F_i/alpha>=0`, `g_i=exp(-theta h_i)`, and

    S_t=sum_i g_i(t wedge tau,Z_(t wedge tau)),
    C_alpha=1+exp(-theta s_alpha/alpha),
    0<=S_t<=C_alpha.

Let the actual normalized source clock be c>=0, so at live senders

    b_q g_i>=-c g_i+C_i,
    C_i(t,z)=g_i(t,z) int q(t,z,w)
                   Phi[g_i(t,z+D0w)/g_i(t,z)]nu(dw)>=0. (CCP1)

At finite stage c is exactly ZDH's `theta(A alpha+eps_j)/alpha`.
All original velocity receivers, including a jump that causes exit,
are included. Define the pathwise increasing capacity

    A_t=int_0^(t wedge tau) sum_i C_i(s,Z_(s-))ds.       (CCP2)

Its expectation is the ordinary-time capacity used in ZDH/ETC/BCT.
This note also controls its distribution along paths. It is not a
new law or an occupation measure evaluated at different receivers.

At the fixed stage A is continuous: it is an ordinary-time integral.
The estimate below proves that it is finite almost surely. Infinite
small-jump activity creates no atom in this compensator. The actual
exit jump belongs to the stopped S semimartingale; it is not deleted
or converted into a fictitious atom of A.

## 2. Exact optional-stopping bound with the current slack retained

The stopped process

    Y_t=exp(c(t wedge tau)) S_t

is a bounded nonnegative submartingale after localization. Its
increasing drift dominates

    Atilde_t=int_0^(t wedge tau) exp(cs) sum_i C_i(s,Z_(s-))ds.

Indeed, CCP1 cancels the derivative of the exponential factor and
leaves the nonnegative full convex capacity plus any additional
nonnegative original source reserve. Conditional Fatou and the bound
`Y_t<=C_alpha exp(cT)` remove the localization. They also prove
integrability of Atilde and of A; the remaining local martingale is
then a true integrable martingale on the bounded strip.

For EVERY bounded stopping time rho<=T in the ACTUAL filtration,

    E[Atilde_T-Atilde_rho | F_rho]
                    <=C_alpha exp(cT)-Y_rho.           (CCP3)

On `{rho<tau}`, this gives the sharper unweighted form

    E[A_T-A_rho | F_rho]
       <=C_alpha exp(c(T-rho))-S_rho
       =(C_alpha-S_rho)+C_alpha[exp(c(T-rho))-1].       (CCP4)

On `{rho>=tau}` the left side is zero. In particular, uniformly
over rho,

    E[A_T-A_rho | F_rho]<=K,
    K=C_alpha exp(cT).                                (CCP5)

Thus the remaining conditional work is bounded by the CURRENT
feature slack plus the remaining physical source allowance, not
just by the initial total budget. This is a genuine conditional
statement on the one law and full source filtration.

The honest stop need not be predictable. The source integral uses
the predictable alive convention, including the stopping jump in
the jump formula. Since A is continuous, `A_rho=A_(rho-)` at every
rho. No predictable stopping atom is omitted in CCP3--5 or in the
embedding below. A possible weak limit of the increasing processes
could acquire atoms; a limiting conditional-filtration statement is
NOT inferred here without a joint passage proving it.

## 3. Conditional factorial and exponential estimates

For `m_rho=E[A_T-A_rho|F_rho]` and every integer n>=1,

    E[(A_T-A_rho)^n|F_rho]
                              <=n! K^(n-1) m_rho.    (CCP6)

For a direct induction, use the pathwise identity for continuous
increasing A,

    (A_T-A_rho)^n
        =n int_rho^T (A_T-A_s)^(n-1) dA_s,

condition the future power at F_s, and apply the preceding conditional
bound inductively. The integration weight dA_s is adapted and
continuous; localization and monotone convergence justify the
conditioning if needed. The last remaining integral has conditional
expectation m_rho. This proves CCP6, retaining the smaller conditional
mean instead of replacing every factor by K.

Consequently, for `0<=zeta<1/K`,

    E[exp(zeta(A_T-A_rho))-1 | F_rho]
                     <= zeta m_rho/(1-zeta K).        (CCP7)

In particular, at the true zero-debit birth the unconditional small
ZDH mean `B=E A_T` gives

    E A_T^n<=n! K^(n-1)B,
    E[exp(zeta A_T)-1]<=zeta B/(1-zeta K).            (CCP8)

At finite stages B retains the genuine source/birth errors. After
the ordered limits it has the ZDH/ETC bounds; no birth or exit term
is suppressed here. For example choosing zeta=1/(2K) gives, for L>0,

    P(A_T-A_rho>L | F_rho)
       <= (m_rho/K)/(exp(L/(2K))-1).                 (CCP9)

Thus large pathwise work has an exponential tail with a prefactor
proportional to the actual small mean. This is stronger than a
first-moment Markov bound on the total work.

The quantity with this tail is the cumulative PREDICTABLE compensator
A_T, not the realized sum of jump costs or receiving heights. A rare
large receiving-height jump can have a small compensator. CCP9 does
not upgrade the original first-height exit bound to an exponential
height tail, and must not be used for that different random variable.

ETC's scalar comparison holds PATHWISE for these increasing
processes on the same law:

    A_theta(t)-A_theta(rho)
       <=(theta/theta0)^2[A_theta0(t)-A_theta0(rho)],
                       theta>=theta0>0.             (CCP10)

Therefore CCP5 can instead use
`K_theta=(theta/theta0)^2 C_(alpha,theta0) exp(c_theta0 T)`.
For large FIXED theta, selecting theta0 of order `1/(A T)` as in
ETC makes this conditional constant polynomial, of order
`max(1,(A theta T)^2)`, after the stated native order. Fixed-stage
errors remain in c_theta0. This does not assert uniformity for an
unbounded alpha-dependent testing parameter.

The uniform finite-stage estimates pass to unconditional limsup
moment and tail bounds for their actual capacities. Identifying a
conditional capacity process in a limiting filtration is a separate
task and is not needed for those uniform prelimit inequalities.

## 4. A maximal embedding for the SAME adapted path

Let Z_t be a bounded nonnegative adapted cadlag process on this law,
and put `Z^*=sup_(0<=t<=T) Z_t`. Then

    E int_0^T Z_t dA_t <=K E Z^*.                    (CCP11)

To prove it, for each level l use the first time Z exceeds l. The
set where `Z_t>l` lies after that stop. Continuity of A means that
no atom at the stopping time is lost. Conditional expectation and
CCP5 bound the expected A mass after this stop by K times its
hitting probability. Integrate over l by the layer-cake formula.
Truncation gives the same conclusion whenever the right side is
finite. Left-limit versions are equivalent for this continuous
integrator.

A useful special case DOES have a precise conditional property.
If `0<=L_T<=1` is a terminal random variable on the actual path and
`Z_t=E[L_T|F_t]`, let `delta=E L_T`. The elementary stopped-martingale
maximal estimate is

    P(Z^*>l)<=min(1,delta/l),
    E Z^*<=delta[1+log(1/delta)]                       (CCP12)

for 0<delta<=1, with the zero case interpreted by continuity.
Combining gives

    E int Z_t dA_t
            <=K delta[1+log(1/delta)].                (CCP13)

The same bound holds for any nonnegative adapted process dominated
by that conditional expectation. It is a concrete potential route
from a TERMINAL small loss to a small capacity-weighted loss, but
the indicated domination must actually be proved for the loss being
used.

Equivalently, for this particular conditional predictor,
`E int Z_t dA_t=E[L_T A_T]`, by conditioning inside the continuous
adapted integral. The stronger exponential bound CCP8 can further
price rare terminal events using the small initial B. Neither
identity converts a generic present-state posterior into a terminal
conditional predictor.

## 5. The precise posterior/maximal gate still missing

The backprojected current-state Brier losses

    A_i(t,z)=int K_(h(t))(y-z) beta_i(t,y)dy

are computed from the CURRENT population and its current output
optimizer. No result above makes `A_i(t,Z_t)` a martingale,
supermartingale, or conditional expectation of a terminal fine
loss in the original path filtration. A martingale posterior given
an entire observation history is a different object from a posterior
conditioned only on the current noisy state. The causal observer
identities do not identify those filtrations.

Likewise a deterministic-time fine-face estimate alone does not
bound the maximum of these losses along a path. Selecting the first
time a large present-state loss occurs changes the sampling law;
the deterministic-time optimizer need not remain the optimizer for
that stopped law. No such stopping-time estimate has been proved
here or imported from the existing fine-face statements.

Thus CCP11 gives a valid source-age-correlated framework if one can
prove a compatible maximal or conditional-predictor estimate. It
does not by itself pay BCT's weighted source term. For deterministic
age weights it reduces to a supremum bound, precisely the type
already limited by BCT's superlogarithmic tradeoff. Exponential
moments of A_T also do not bound the instantaneous density dA/dt;
capacity can concentrate into short intervals without violating
those moments.

The next concrete mathematical action is to find a terminal loss
or observation filtration for which the ACTUAL current's weighted
source factor is dominated by a conditional predictor as in CCP13,
or to prove a direct stopping-time fine estimate on that same law.
Without one of these additional properties the endpoint gate and
the unrestricted target remain open.
