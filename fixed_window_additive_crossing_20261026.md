# A source-specific crossing sampler with a common additive velocity field

Date: 2026-10-26. Author: `/root/reset_translation`.
Status: complete auxiliary candidate, self-checked; independent audit pending.
This proves a positive comparison mechanism for additive kernels and for a
bounded-rate residual subclass. It does not cover arbitrary infinite-activity
state dependence and is not a resolution of the full target.

The input is the maintained-proximity geometry of
`fixed_window_proximity_20261026.md`, frozen
`93b273ec4bf598c9ff8e1c2d9c026871eccfac9e`, together with the actual gap and
energy budgets of the same law. The proof below states the necessary
budgets explicitly, so it does not assume an unproved budget transfer.

## ACF1. Observable and actual source-path hypotheses

Work in d=1 and write sigma=2s. Use the forward trajectory convention
`X'=V`. Let `0<=g<=1` be a classical observable such that along every
original trajectory, until a fixed inner domain/time stop,

    (partial_r+v partial_x+L_K)g=b,   |b|<=eta.       (ACF1.1)

This is precisely the target's backward martingale identity after the
harmless reflection `g(r,x,v)=f(t_star-r,-x,v)`, with reflected kernel.
No forward solution convention for f is being substituted.

Let two actual source paths `(X_i,V_i)`, i=0,1, share the elapsed clock
on an interval `J=[a,a+H]`, H>0. They may include the first-coordinate
controls from FWP; the following hypotheses are all that are used.
Before their common source stop tau_src, their source velocities lie in
`[-R,R]`, for a fixed R<1, and their positions remain in a fixed compact
spatial subinterval with room for the short probes below. Define

    M_0=E sup_(r in J,r<=tau_src) g(r,X_0(r),V_0(r)),
    M_1=E sup_(r in J,r<=tau_src) [1-g(r,X_1(r),V_1(r))],
    E_i=E integral_(J intersect [0,tau_src))
                       Gamma_K(g)(r,X_i(r),V_i(r)) dr.

Suppose an event E_src of probability at least p>0 has

    tau_src>a+H,
    |X_0(r)-X_1(r)|<=l for EVERY r in J.             (ACF1.2)

Stopped source paths can be continued as constant spatial paths after
tau_src for the geometric formulas; all g/energy terms after tau_src are
set to zero, and all probes stop when tau_src is reached. No martingale
claim is made for that artificial continuation.

Choose numbers `R<u_-<u_+<1` and `e>0` so that

    c=u_--e-R>0,     u_++e<1.

Let H_+ be a bounded probability density on `[u_-,u_+]`, and H_- its
reflection. Constants below may depend on these fixed choices, the
inner-domain margins and d,s,lambda,Lambda, but not on l or on g.
Assume `l/c<=H/2`, and launch times will be uniform on `I=[a,a+H/2]`.

## ACF2. Exact deterministic coarea for one common velocity field

Fix any source-path realization with `|X_i'|<=R`. Let Z be any cadlag
function on J with `sup_J |Z|<=e`. For each u in the positive receiving
interval, put

    q_u(t)=u+Z_t,
    A_i(t)=integral_a^t q_u(s)ds-X_i(t).

Both A_i are absolutely continuous and strictly increasing, with
derivatives between c and
`C=u_++e+R`. A probe launched at time r from X_0(r), with velocity field
q_u(t), intersects the moving target X_1 at the unique time tau satisfying

    A_1(tau)=A_0(r).                                (ACF2.1)

For launch times with `0<=X_1(r)-X_0(r)<=l`, this crossing has
`r<=tau<=r+l/c`. Wherever the inverse is defined,

    tau'(r)=[q_u(r)-V_0(r)]/[q_u(tau(r))-V_1(tau(r))]
                         in [c/C,C/c]              (ACF2.2)

for almost every r. This follows from the elementary chain rule for
strictly monotone absolutely continuous maps whose derivatives are
bounded above and below. Jumps of Z cause no difficulty: its primitive
is absolutely continuous and the identity is asserted almost everywhere.

Consequently for every nonnegative measurable F(t,u),

    integral_(admitted r in I) F(tau(r),u) dr
                         <=(C/c) integral_J F(t,u)dt. (ACF2.3)

Any extra restriction of the admitted launch set only decreases the
left side. For the negative receiving interval use
`A_i(t)=X_i(t)-integral_a^t q_u(s)ds`; the same proof applies to starts
with `0<=X_0(r)-X_1(r)<=l`. The two orientations therefore give the same
bound, with at most a factor two after their contributions are added.

The common-field property is essential. The probe starts at velocity
`u+Z_r`, not u. A family `u+(Z_t-Z_r)` would introduce the launch-dependent
term Z_r in the future velocity field and would not satisfy ACF2.2.

## ACF3. Realize the field by the actual additive kernel

First assume

    K(r,x,v,v+w)=k_add(r,w),

where k_add is even and has the stated stable upper and lower bounds.
Let Z_a=0 and let Z have independent additive increments with these
time-dependent jump densities, independent of both source paths. Such a
process is given directly by the compensated Poisson construction.
The standard large-jump split and L2 maximal bound yield

    q_Z:=P{sup_J|Z|>e}<=C_sigma Lambda H e^(-sigma).  (ACF3.1)

Choose launch r uniformly in I, independently of the source paths and Z.
If the source is already stopped or `|Z_r|>e`, launch no probe. Otherwise
choose u with density H_+ when X_1(r)>=X_0(r), and H_- when the inequality
is reversed; u is otherwise fresh and independent. The probe starts at

    (X_0(r),u+Z_r),
    V_probe(t)=u+Z_t,
    X_probe(t)=X_0(r)+integral_r^t (u+Z_s)ds.        (ACF3.2)

Conditional on its initial data and the histories through r, this is an
ACTUAL original trajectory: future increments Z_t-Z_r are independent
of that history and have exactly the additive original kernel. Knowing
the source paths in advance does not affect this assertion, since their
entire driving noises are independent of Z. The original velocities and
residual noise of the source paths are not changed.

Stop the probe at its first spatial intersection with X_1, or at
`r+l/c`, tau_src, or its own inner domain/time exit, whichever comes
first. At a genuine crossing retain its actual velocity `u+Z_tau`.
On `E_src intersect {sup_J|Z|<=e}`, every launch succeeds, with all states
inside the chosen inner domain if l is sufficiently small. In particular

    P(success and sup_J|Z|<=e)>=p-q_Z.              (ACF3.3)

The following estimates make no density claim for a generic exit law.
They use the actual shared additive realization in ACF3.2 and the exact
coarea identity ACF2.3.

## ACF4. Both labels are paid on the actual sampling law

At any admitted source point v in [-R,R], and any receiving density H
bounded uniformly and supported in a fixed subinterval of (-1,1), the
stable lower bound and Cauchy--Schwarz give

    integral H(u)|g(r,x,u)-g(r,x,v)|du
                       <=C sqrt(Gamma_K(g)(r,x,v)). (ACF4.1)

This also holds for the shifts H_+(u-Z_r), H_-(u-Z_r) used at launch,
on the guard `|Z_r|<=e`. Averaging in r and using Cauchy--Schwarz in time,
the initial probe value is at most

    E[1_launch g(r,X_0(r),u+Z_r)]
                         <=M_0+C sqrt(E_0/H).       (ACF4.2)

Optional stopping for ACF1.1 along the actual probe, with the stopping
jump retained and all values nonnegative, gives

    E[1_launch g(at probe stop)]
                 <=M_0+C sqrt(E_0/H)+eta l/c.       (ACF4.3)

For the high label at the moving target, first fix the source paths and
the ENTIRE Z path on `{sup_J|Z|<=e}`. For each u, apply ACF2.3 to

    F(t,u)=1_(t<tau_src)
       |g(t,X_1(t),u+Z_t)-g(t,X_1(t),V_1(t))|.

Integrate u against each fixed H_+ and H_-, then r against the launch
density 2/H. At every t, the change of variable w=u+Z_t leaves a bounded
receiving density on a fixed admitted interval. ACF4.1 therefore bounds
the high receiving error by

    E[1_success 1_(sup|Z|<=e)
       |g(tau,X_1(tau),u+Z_tau)-g(tau,X_1(tau),V_1(tau))|]
                         <=C sqrt(E_1/H).          (ACF4.4)

The source path's own high gap at ANY such time is bounded by its path
supremum, whose expectation is M_1. Combining ACF3.3 and ACF4.4 yields

    E[1_success 1_(sup|Z|<=e) g(at crossing)]
                 >=p-q_Z-M_1-C sqrt(E_1/H).         (ACF4.5)

The crossing state in ACF4.5 is the SAME state used in ACF4.3; no fresh
velocity is substituted at a predictable crossing time. Comparing them
gives the quantitative source-specific inequality

    p <= q_Z+M_0+M_1+C sqrt(E_0/H)+C sqrt(E_1/H)+eta l/c.
                                                          (ACF4.6)

Thus, once H is chosen so that q_Z<p/2, maintained proximity of fixed
positive probability is incompatible with vanishing actual low/high
path gaps and energies in this additive class. It uses the solution
identity, not an assumed translation modulus of observation measures.

## ACF5. Bounded-rate state-dependent residuals

Now let

    K(r,x,v,v+w)=k_add(r,w)+J(r,x,v,w),
    J>=0,   sup_(r,x,v) integral J(r,x,v,w)dw<=R_res<infinity,

and assume the actual additive-plus-finite-jump construction. A constant
rate R_res Poisson clock with state-dependent receiving marks realizes
J, with null marks if its total rate is smaller. This construction does
not require a common finite increment dominating measure. The source
paths keep their FULL original generators K, including every J jump.

For the probes, introduce an independent rate-R_res proposal clock on
all of J. Under the original probe law P_probe, its absence on J has
probability `exp(-R_res H)` and is independent of the source paths,
the additive Z field, launch and initial receiving mark. Conditional on
that event, the probe is exactly the additive common-field process
ACF3.2. Denote that conditional law by Q_probe. For nonnegative terminal
observables,

    E_Q_probe G <= exp(R_res H) E_P_probe G.          (ACF5.1)

The original probe satisfies ACF1.1, so ACF4.3 under P_probe is unchanged,
with Gamma_K controlling its initial receiving value. Under Q_probe the
coarea proof ACF4.4--5 is unchanged because the SOURCE paths still have
the full K law and their original Gamma_K budgets. Consequently

    p <= q_Z+M_1+C sqrt(E_1/H)
       +exp(R_res H)[M_0+C sqrt(E_0/H)+eta l/c].       (ACF5.2)

For every fixed R_res this again contradicts vanishing source gaps and
energies. The factor may be enormous; no independence from R_res is
claimed. This is a genuine finite-rate change of law, not deletion of
unrecorded infinite-activity residual noise.

## Exact unresolved full-class interface

For an arbitrary increment-even target kernel one can split off an
additive lower stable kernel, but its remaining nonnegative jump measure
usually has INFINITE total rate near zero. Then the no-residual-proposal
event has probability zero, and ACF5.1 supplies no finite comparison.

Nor can the remaining state-dependent small jumps be silently inserted
into the single field Z_t. Their accepted increments depend on the
launch time, chosen u and current probe state; the common-field identity
ACF2.1, hence its coarea density estimate, is then unavailable. A small
uniform displacement of each individual probe is not that identity.

A full-class continuation needs a replacement for ACF5.1 that pays the
source-specific loss from the actual infinite-activity residual, or a
new crossing-sampling identity retaining that residual. The finite-rate
benchmark above identifies exactly where this extra argument must act.
