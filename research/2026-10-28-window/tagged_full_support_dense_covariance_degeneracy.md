# Tagged full support forces dense conditional covariance degeneration

Date: 2026-10-28. Author: `/root/mixed_current`.
Status: new actual-law auxiliary candidate. The complete target remains open.
The proof uses the audited selected-original-jump enlargement lemma OJS and
the audited conditional adjoint overlap lemma CAO. No transition density,
independence of residual motion, or same-clock overlap is inferred.

Inputs:

- `entropy_approximation_original_jump_skeleton.md` (OJS), especially OJS1.
- `conditional_covariance_adjoint_overlap.md` (CAO), frozen source
  `8239f5ca07a37993f6f6de34bf1954e6c64848a8`, and its separate audit.
- `weighted_velocity_variance_production.md` (WVP), frozen source
  `27e52adeddb792386f171ec2e2f4fda440e605af`.
- The exact conservative limiting spatial color law in LSP.

## TFS1. Actual predictable stable laws have tagged phase full support

Let an existing conservative kinetic law on [0,T] have X'=V, no continuous
velocity martingale, zero symmetric-truncation drift, and predictable even
jump density

    lambda |w|^(-d-sigma)<=K_t(w)<=Lambda |w|^(-d-sigma),
    0<sigma<2,       0<lambda<=Lambda.                         (TFS1.1)

The coefficients may depend on the whole past. If A_0 is any initial-sigma-
algebra event with positive probability, then, for every deterministic t>0
and every nonempty open phase set U,

    P(A_0, (X_t,V_t) in U)>0.                                (TFS1.2)

There is also a uniform quantitative version. Fix t_0>0, R_0,R_1<infinity,
and suppose |X_0|+|V_0|<=R_0 on A_0, with P(A_0)=p>0. For t in [t_0,T],
|x_*|+|v_*|<=R_1 and 0<r<=1,

    P(A_0, |X_t-x_*|<r, |V_t-v_*|<r)
       >= c p exp[-C r^(-beta)],
    beta=2 sigma/(2-sigma).                                 (TFS1.3)

Constants depend only on d,sigma,lambda,Lambda,t_0,T,R_0,R_1. No initial
density or moment outside A_0 is required. This is a small-ball probability
bound; it does not assert absolute continuity of the endpoint law.

## TFS2. Suppress residual large jumps while retaining the steering channel

Fix a finite even density J<=lambda |w|^(-d-sigma), supported away from zero,
and select it from the ORIGINAL jumps using independent uniform marks. Write
N for this selected channel and N^R for the remaining jumps. In the enlarged
original filtration their compensators are J(w)dw dt and
[K_t(w)-J(w)]dw dt. Let epsilon be smaller than the distance of supp J from 0.

Let N_big^R count residual marks with |w|>epsilon, and let

    ell_t=int_(|w|>epsilon)[K_t(w)-J(w)]dw,
    D_t=exp(int_0^t ell_s ds) 1_{N_big^R([0,t])=0}.           (TFS2.1)

The bound ell_t<=C_(d,sigma)Lambda epsilon^(-sigma) makes this stochastic
exponential a bounded martingale. In particular

    E[D_t|F_0]=1,
    0<=D_t<=exp(C Lambda T epsilon^(-sigma))=:L_epsilon.       (TFS2.2)

Define Q by dQ=D_t dP on the interval [0,t]. It preserves the initial law
and all initial labels. Orthogonality of the three disjoint marked categories
shows that, under Q,

- selected jumps retain compensator J(w)dw ds;
- residual jumps with |w|<=epsilon retain their original compensator;
- residual jumps with |w|>epsilon have zero compensator.

For example multiplying a selected or small-residual compensated integral by
D produces no jump covariation, so its compensated martingale property is
unchanged. The new total jump density is

    K_s(w)1_(|w|<=epsilon)+J(w).                             (TFS2.3)

The removed density `[K_s-J]1_(|w|>epsilon)` is even. Its first moment on
every bounded annulus vanishes, so the symmetric-truncation drift acquires no
correction. This argument never removes the selected marks by accident.
The new law is absolutely continuous, not equivalent, to P; no theorem
requiring a global stable lower bound is applied under Q.

Under Q, N remains a Poisson random measure with deterministic intensity J,
independent of F_0. Write q=int J. The retained velocity decomposition is

    V_s=V_0+sum_(u in N,u<=s) W_u+M_s,
    X_s=X_0+sV_0+sum_(u in N,u<=s)(s-u)W_u+int_0^s M_a da,    (TFS2.4)

where M is the square-integrable small-residual martingale. No second moment
of V_0 is needed to define M. OJS1 applies under Q: after revealing the ENTIRE
selected skeleton on [0,t], M remains a martingale, as do its quadratic-test
compensators. Therefore conditional Doob and the stable upper bound give

    Q(sup_(s<=t)|M_s|>a |N,F_0)
       <= C_(d,sigma)Lambda T epsilon^(2-sigma)/a^2.           (TFS2.5)

The estimate holds almost surely for the full skeleton and initial data.
It is not an assertion that M is independent of the selected marks.

## TFS3. Two-jump steering and positive probability

Fix t>0 and a target phase ball. Compact exhaustion and a countable cover
give a positive-probability initial event A inside A_0 on which (X_0,V_0)
is as close as desired to some fixed center (x_0,v_0). Put s_1=t/3 and
s_2=2t/3. With

    Delta x=x_*-x_0-tv_0,       Delta v=v_*-v_0,

the two reference marks

    w_1=(3/t)Delta x-Delta v,
    w_2=2Delta v-(3/t)Delta x                              (TFS3.1)

steer the ballistic reference exactly to (x_*,v_*). If either mark is zero,
perturb the target position by an arbitrarily small amount inside its open
target ball. The two forbidden values form at most two points along any
chosen line, so the perturbation can make both marks nonzero.

Choose small mark balls B_j centered at w_j and disjoint from zero, and let
J be lambda |w|^(-d-sigma) restricted to the union of these balls and their
reflections. This is a finite even channel. Choose two disjoint small time
windows I_j around s_j. By continuity of the finite-dimensional ballistic
map, localization of the initial event and sufficiently small windows/balls
make every reference endpoint lie strictly inside half the target tolerance.

Let E be the selected-skeleton event of exactly one selected jump in each
I_j, with its mark in B_j, and no other selected jumps on [0,t]. Then

    Q(E)=exp(-qt)|I_1||I_2|(int_(B_1)J)(int_(B_2)J)>0,        (TFS3.2)

and E is independent of F_0. Choose a>0 so that a and ta are below the
remaining velocity and position tolerances. Finally choose epsilon below
the channel support and so small that the right side of (TFS2.5) is <=1/2.
On A intersect E intersect {sup|M|<=a}, (TFS2.4) lands in the target ball.
Thus

    Q(A, endpoint in target)>=P(A)Q(E)/2>0,
    P(A, endpoint in target)>=P(A)Q(E)/(2L_epsilon)>0.         (TFS3.3)

This proves TFS1.2. Crucially the noise failure probability is bounded
CONDITIONALLY on each selected skeleton before multiplication by its small
probability. No polynomial error is subtracted from an exponentially rare
prescribed path event.

## TFS4. Uniform constants give the small-ball lower bound

Here are the quantitative choices proving TFS1.3. Constants in this paragraph
depend only on the parameters listed there. Cover the compact initial phase
box by at most C r^(-2d) boxes of diameter c_0 r. One such box has intersection
A with A_0 of probability at least c p r^(2d). Its center stays in a fixed
compact set. The reference marks from (TFS3.1) are uniformly bounded because
t>=t_0.

Both marks can be kept uniformly away from zero at scale r. Consider the
three target position perturbations `x_*+k(r/16)e_1`, k=-1,0,1. Consecutive
w_1 values differ by `3r/(16t)e_1`, while the corresponding w_2 values differ
by its negative. Choose gamma>0 smaller than 3/(64T). For each mark, at most
one of the three values has norm <gamma r. Therefore one choice has

    gamma r<=|w_1|,|w_2|<=C.                                (TFS4.1)

Take mark-ball radii c_1 r and time-window lengths c_2 r, with fixed small
c_1,c_2, so that the reference steering errors and the target perturbation
use less than half the final tolerance. The windows fit around t/3,2t/3
uniformly for t>=t_0. The even channel satisfies

    q<=C r^(-sigma),        int_(B_j)J>=c r^d.                (TFS4.2)

Indeed its support is outside a ball of radius c r, while every desired
mark ball lies in one fixed bounded velocity region. It follows that

    Q(E)>=c r^(2d+2) exp(-C r^(-sigma)).                      (TFS4.3)

Choose a=c_3 r/(1+T), and

    epsilon=c_4 r^[2/(2-sigma)],                            (TFS4.4)

where c_4 is fixed sufficiently small. Since 2/(2-sigma)>1, epsilon stays
below the channel support for all 0<r<=1, and (TFS2.5) is <=1/2. Now
L_epsilon<=exp(C r^(-beta)), beta=2sigma/(2-sigma)>sigma. Formula (TFS3.3)
gives

    P(A_0, endpoint in target)
       >=c p r^(4d+2) exp[-C(r^(-sigma)+r^(-beta))].           (TFS4.5)

Absorbing the polynomial and smaller exponent into the last exponential
proves (TFS1.3). All changes of law and channels may depend on the target
ball; the claimed lower bound is for the original law in every case.

## TFS5. Consequence for LSP: covariance degenerates on every open ball

Let an exact LSP limiting law have both initial label masses positive and
`I=chi(t,X_t)` for dt tensor P-almost every point. For i=0,1 define

    mu_i(dt,dx)=dt P(I=i,X_t in dx),       mu=mu_0+mu_1,
    A(t,x)=E[exp(-|V_t|^2)(1,V_t) tensor (1,V_t)|t,X_t=x].

Every nonempty open spacetime set Omega contained in (0,T)xR^d has

    mu_0(Omega)>0,                  mu_1(Omega)>0.             (TFS5.1)

To see this, put an open time-space rectangle inside Omega and apply TFS1.2
at every time in its interval to each initial tag. The probabilities are
measurable and strictly positive, hence have a strictly positive integral.
Spatial continuity of X gives an alternative occupation proof from one
interior observation time.

Now take any open spacetime ball B with closure inside (0,T)xR^d. CAO proves
that A>=kappa I mu-a.e. on this connected B would force one color to have
zero mass there, contradicting (TFS5.1). Consequently, for every kappa>0,

    mu(B intersect {lambda_min(A)<kappa})>0,                  (TFS5.2)
    ess inf_(B,mu) lambda_min(A)=0.

Because A has a structural upper bound, the equivalent determinant statement
is

    ess inf_(B,mu) det A=0.                                 (TFS5.3)

Thus every exact sharp-failure law must have conditional moment degeneracy
in every open spacetime ball, in the occupation-essential sense. This is
stronger than allowing one isolated degenerate interface. It does not say
that det A=0 mu-a.e., nor give a lower bound for the amount of low-determinant
mass. It concerns the combined two-color law; it does not claim (TFS5.2)
separately for each tag.

## TFS6. Fixed-noise matrices are positive, but colors lose a shared coefficient

This section records exactly why applying WVP or CAO after averaging does
not yet prohibit (TFS5.2). Let gamma_r be a Gaussian spatial mollifier, with
physical time retained exactly, and write

    p=mu_t*gamma_r,          p_i=(mu_i)_t*gamma_r,
    M=(A mu_t)*gamma_r,      M_i=(A (mu_i)_t)*gamma_r,
    H=(G mu_t)*gamma_r,      H_i=(G (mu_i)_t)*gamma_r,
    A_r=M/p,        G_r=H/p,        h_i=p_i/p.                (TFS6.1)

Here G is the true bounded generator source from CAO5. The exact convolved
current equations read

    Div M=H,                    Div M_i=H_i.                 (TFS6.2)

At individual deterministic times M and A_r mean their canonical versions
`E[exp(-|V_t|^2)(1,V_t) tensor (1,V_t) gamma_r(x-X_t)]` and M/p.
The dt-disintegrated fields in (TFS6.1) agree with these for almost every t.

The fixed-time phase support theorem makes A_r positive definite for each
r>0 and every (t,x) with t>0: the positive spatial observation kernel gives
positive weight to neighborhoods of d+1 affinely independent velocities.
Continuity of bounded smooth weighted moments and stochastic continuity make
A_r continuous in (t,x), hence uniformly positive on each compact region for
fixed r. Quantitatively TFS1.3, with finitely many fixed velocity anchors,
gives a lower bound of the form

    A_r>=c exp(-C r^(-beta)) I                               (TFS6.3)

on compact regions bounded away from t=0, provided one fixed compact initial
event has positive mass. For each fixed velocity anchor, apply TFS1.3 to a
phase ball centered at that velocity and at the SAME observation position x,
with radius delta r for one fixed small delta. Then gamma_r(x-X)>=c r^(-d)
on the event, while p<=C r^(-d). No distant-position exp(-c/r^2) factor is
introduced. Polynomial losses are absorbed into the displayed exponential.
This bound is allowed to vanish very rapidly as r->0.

The two smoothed colors do NOT solve the same source equation with this A_r.
The exact discrepancy is

    C_i=M_i-h_i M,
    R_i=H_i-h_i H,

    Div(A_r p_i)=G_r p_i+R_i-Div C_i.                        (TFS6.4)

In the observation posterior, C_i is p times the covariance of the binary
label and the bounded matrix `exp(-|V|^2)(1,V) tensor (1,V)`. Similarly R_i
is the posterior covariance with the bounded true generator source. If
`R_label(r)=int_0^T int p h_0 h_1 dxdt`, then the binary covariance formula
gives, entrywise or in any fixed finite-dimensional matrix norm,

    ||C_i||_(L1(dt dx))+||R_i||_(L1(dt dx))
                                   <=C R_label(r).           (TFS6.5)

Indeed `Cov(1_I=i,B)=h_i(1-h_i)(E[B|I=i]-E[B|I!=i])`, and B is bounded.
There is no hidden square-root loss in (TFS6.5). Nevertheless the divergence
in (TFS6.4) remains an unpaid derivative of this covariance current. Spatial
bounded-score estimates introduce an inverse observation scale; physical-time
derivatives cannot simply be estimated by spatial smoothing. LSP's available
logarithmic label-risk decay does not supply the missing derivative budget.

Likewise WVP controls an averaged nonlinear variance and its cubic spatial
commutator. Essential infimum zero on every ball is compatible with positive
averaged variance, and TFS5 gives no quantitative amount of degenerate mass.
Thus bounded-score averaging alone supplies neither a contradiction to dense
degeneration nor a shared-coefficient equation to which CAO can be applied.

## TFS7. Next exact mathematical obligation

The new unconditional conclusion is tagged phase full support, including the
stretched-exponential small-ball lower bound, for every existing predictable
stable law. Together with CAO, any LSP failure must exhibit dense occupation-
essential covariance degeneration. To exclude it, one now needs either a
quantitative lower bound on the amount/geometry of that degeneration that
contradicts actual variance production, or a paid cancellation for the exact
covariance current in (TFS6.4). None is proved here.
