# Drift-augmented height obstacles pay prescribed physical forces

Date: 22 November 2026. Author: `/root/proof_challenge`.
Identifier: **DAH35**.
Status: **finite-law theorem and subcritical clock-spreading extension;
independent audit requested**.

The full height obstacle can include bounded deterministic velocity drifts
among its auxiliary actions. The resulting genuine contact inequality pays
a first velocity derivative in addition to the full receiving curvature.
It therefore supports arbitrary prescribed bounded physical velocity forces,
with the same original-height and expected-clock budget. This changes the
contact class; it does not assert a gradient estimate for the bare stable
obstacle, which SGC35 correctly disproves when sigma is below one.

The height/gradient construction is valid for every `0<sigma<2`. Its
half-space clock-spreading consequence is proved here only for
`0<sigma<=1`. It does not give phase communication or the target theorem.

## 1. Exact inherited inputs and literal finite controls

Use HSC35, `contact_full_height_stable_obstacle_and_natural_clock.md`,
`0e8249ad3d1424af7cec8284c31d0acd452aa368`, with its complete nonnegative
original F, actual exterior rewards, classical finite-stage jets,
sub-sigma growth, receiving/operator moduli, true exits and source

    (Y+L_k)F<=C_src,       lambda<=k(w)=k(-w)<=Lambda.       (D1)

Its independent audit is `395a0b5dd3c73faa00e961fa54b896e65350b6ad`.
Fix the same constants

    0<c<lambda,  0<eta0<lambda-c,
    M=Lambda-c,  eta1=lambda-c-eta0>0.

Fix a force amplitude `B>0` and a retained fraction `0<theta<1`.
All vector inequalities below use coordinatewise bounds unless a norm
is named. Add the finite drift corners

    b in {-B,+B}^d                                      (D2)

to every finite stable-floor row `a_I` in HSC. On each frozen auxiliary
observation, the literal velocity generator is

    L_(a_I)+b.grad_v,

implemented by the exact eta0-stable base, the finite compound Poisson
excess, and the deterministic translation `b u`. The frozen physical
calendar and position do not move during this auxiliary interval. Exit
from the declared open velocity/height domain is observed continuously
and receives the full original F.

On each physical mesh segment, choose an arbitrary post-reset-history-
measurable constant force u satisfying

    |u_l|<=theta B  for every coordinate l.             (D3)

Hold it fixed until the next deterministic physical mesh time, and run

    dV=u dt+dJ^c_t,       dX=V dt.                      (D4)

This permits any prescribed finite piecewise control rule of that form.
It does not assert a construction for an unregularized arbitrary feedback
SDE. Conditional on the segment's initial history, D4 is a constant stable
kinetic law plus a deterministic polynomial translation; its positive-age
phase density gives the same a.e.-source legality as HSC. The exact native
ZBU sources are pointwise in any event.

## 2. Observed obstacle and attained terminal reward

Freeze `(t,x)` and use the same bounded open domain D with `F<H` as HSC.
For a corner pair `(I,b)` put

    theta_(I,b)=h wedge tau_D^(I,b),
    T_(I,b) f(v)=E_v f(V_(theta_(I,b)))
                                +q E_v theta_(I,b).    (D5)

The finite-step reward is integrable: bounded deterministic displacement
on a step does not alter the sub-sigma moment of the full stable exit.
Take the minimum over this finite enlarged action list in HSC's iteration.
It decreases to the Borel value S, and the first minimizing action at a
continuation state is a Borel selector. The proofs of finite mean duration,
finite mean observation count and attained reward are unchanged:

    F(sender)-E F(receiver)=W+q E tau_aux,
    W=F-S>=0,     q E tau_aux<=S(sender).                (D6)

In particular, terminal integrability follows from the exact decomposition
into accumulated actual terminal rewards and a surviving term bounded by
`H P(N>n)`. No moment of order sigma and no second velocity moment is used.
The optimality statement compares policies with the same observation and
forced-exit rules.

The full fixed-stage operators
`L_(a_I)F+b.grad_v F` are bounded and uniformly continuous on the required
buffered compact source set. The added term is continuous by the original
classical premise and the list of b is finite. The usual small-displacement
argument now includes the deterministic bound `sqrt(d) B h`; choose h so
this is less than half the chosen displacement radius. Thus at a buffered
contact `S=F`, the short-step comparison gives

    (L_(a_I)+b.grad_v)F>=-q-epsilon_h
                    for every chosen pair (I,b).       (D7)

No derivative of S is taken.

## 3. A genuine gradient reserve at contacts

The drift corners minimize the linear term exactly:

    min_b b.grad_v F=-B |grad_v F|_1.

Only the stable negative excess needs HSC's finite mark approximation.
Consequently D7 implies, up to its declared observation/mark error,

    M N_F-eta0 P_F+B |grad_v F|_1<=q+error.             (D8)

After each auxiliary excursion, resume physical motion only at an attained
contact inside the inner physical guard. On the next live physical segment,
the field and full receiving extrema have their fixed-stage moduli, and
its displacement is bounded by the stable maximal displacement, bounded
source velocity times the mesh, and `sqrt(d) B` times the mesh. Therefore
one can choose the final physical mesh so that the expected integral of
the positive violation in D8 is at most epsilon. The finite-control list,
B, source/receiving boxes, alpha and classical stage are fixed before this
mesh choice. This is the same conditional finite-stage argument as HSC,
with no structural derivative bound being assumed.

The original source and the strict stable split give

    A_c F:=(Y+L_c)F
      <=C_src-(lambda-c)P_F+M N_F
      <=C_src+q-eta1 P_F-B|grad_v F|_1+error.           (D9)

For the actual force D3, let `A_u=Y+u.grad_v+L_c`. Then

    A_u F<=C_src+q-eta1 P_F
                      -(1-theta)B|grad_v F|_1+error. (D10)

This is the source inequality on the ACTUAL controlled law. The reserve
is obtained by enlarging the auxiliary action set before constructing
that law, not by transferring a gradient bound from a different law.

## 4. Full height, original action, gradient and clock budgets

Let `H0=E F(initial)` and

    K=H0+(C_src+q)T+epsilon.

Telescope D10 on all live physical segments and D6 on all performed
auxiliary excursions, including the true terminal receiver. This gives

    E F(terminal)+eta1 E int_physical P_F dt
       +(1-theta)B E int_physical |grad_v F|_1 dt
       +E sum W+q E U_aux<=K.                         (D11)

Every term is nonnegative. Finite reset count at the chosen physical mesh
and the separate D6 bound at each bounded-height live sender justify the
telescope without assuming the resulting estimate in advance.

Dropping the extra negative gradient term in D8 gives

    E int_physical N_F dt
       <=[qT+(eta0/eta1)K+epsilon]/M.                  (D12)

The signed physical action is at least `-H0`, since actual terminal height
and the total auxiliary height drops are nonnegative. Its positive part
is at most `C_src+q+error`; hence

    E int_physical |A_u F| dt
                         <=H0+2(C_src+q)T+2epsilon.  (D13)

Subtracting the full constant-row collision action and the paid force
term yields a bound on `E int |YF|`. More explicitly the latter is at most
D13 plus `c E int(P_F+N_F)` and
`theta B E int|grad_v F|_1`. The original collision action is bounded by
`Lambda E int(P_F+N_F)`, so the original full source action is paid too.

The operational clock remains

    E U_op<=2T+(H0+C_src T+epsilon)/q.                 (D14)

In particular this bound has NO dependence on B. Of course the actual
velocity law now has a predictable deterministic drift of Euclidean
magnitude at most `B_*=sqrt(d)B`. Its full source-even stable row remains
between `lambda_*=min(c,eta0)` and `Lambda_*=max(c,M)` at every operational
instant. The new drift is part of the literal law and is never hidden in
an uncompensated jump convention.

The exponential calculation of HSC also survives. For `G=exp(-aF)`, the
continuous drift obeys the ordinary scalar chain rule, whereas the full
collision Bregman term is unchanged. The sampled auxiliary exponential
energy follows solely from D6 and is therefore unchanged as well. One
obtains the same order `a K` bound on physical original/reference feature
energy, sampled auxiliary Snell-feature energy and maximal feature loss,
with the additional nonnegative weighted gradient reserve. In particular

    E int_physical |grad_v G|_1 dt
       <= a K/[(1-theta)B].                           (D15)

This unweighted estimate tends to zero for the native choice `a=alpha/2`
at each fixed B and fixed K. It is not asserted at arbitrary auxiliary
interior times or at singular physical stopping-time traces.

## 5. Honest exits with bounded operational drift

Write the actual operational velocity as

    V_u=v0+J_u+int_0^u b_s ds,       |b_s|<=B_*.

The predictable jump part J has the full even stable row bounds above.
The stopped large/small-mark estimate still applies to J itself. For an
actual stop U with finite expectation and sufficiently large R,

    P(sup_(u<=U)|V_u-v0|>R)
        <= C E U R^(-sigma)+2B_* E U/R.               (D16)

Indeed on `U<=R/(2B_*)` the drift is at most R/2, and the complementary
probability is bounded by Markov's inequality. The case B_*=0 has only
the first term. This does not require a second moment of a stable exit.
Position still satisfies `X=X0+int V dt` with no auxiliary position
motion, so D16 controls the actual joint source-box failure.

The literal terminal height in D11 gives the same height-exit bound
`2K/H` with the inner/outer guards `F<H/2` and `F<H`. These bounds can be
made as small as desired at fixed B by selecting R and H. There is no
operational-time cap.

## 6. Half-space spreading with bounded drift when sigma is at most one

The CTS35 theorem, exact `a64ea57212d09783c5fa0f01cfb97ae128b88042`,
extends to the following literal law for `0<sigma<=1`:

    dV=b_u du+dJ_u,        |b_u|<=B_*,
    dt=a_u du,            dX=a_u V_u du,
    0<=a_u<=1,            E U<=C_*,  t_U<=T.          (D17)

All row bounds, actual exit conventions and completion/failure definitions
are those of CTS. The constants may now also depend on B_*.
For every fixed direction and translated half-space there is a structural
positive p* such that

    P(premature completion failure
       or completed endpoint in that half-space)>=p*. (D18)

Here and below a half-space threshold and bounded initial phases are fixed
as in CTS. The statement does not claim that both half-space events occur
on one path.

### Reconstruction of the annulus proof with drift

Choose CTS's early operational window t0 also so that `B_* t0<=1`.
Before its first large proposal and before the stopped small-jump noise
exceeds its fixed guard, the velocity is therefore bounded by the old
initial bound plus two. This only changes the fixed early spatial bound.
The early good operational measure is still at least a positive multiple
of t0, and the predictable compensated count of the first large proposal
in each inward annulus A_R gives

    P(E_R)>=a0 R^(-sigma).

The common lower-row acceptance event and disjointness over the chosen
annuli are unchanged. The counting integrand uses the predictable
pre-jump no-earlier-proposal indicator, exactly as in the audited CTS
clarification.

After that accepted inward jump, choose the candidate long-tube duration

    l_R=kappa R^sigma.

The jump martingale's conditional maximal estimate makes its deviation
less than R/8 throughout this interval with probability at least 3/4 once
kappa is a sufficiently small structural constant. Choose additionally
`kappa B_*<=1/8` and `R>=1`. Since sigma<=1,

    B_* l_R<=B_* kappa R<=R/8.

Thus the actual velocity remains in the same inward cone, with a harmless
change of the numerical constants. If physical time completes during
that tube, the remaining positive physical duration forces the terminal
position into the declared inward half-space, as in CTS. Outside the
half-space/failure event the actual operational clock must therefore
last at least l_R on the good annulus event.

For finitely many disjoint radii R_n, the same sum gives

    E U>=kappa a1 N-kappa beta sum_(n<=N) R_n^sigma,

where beta is the probability in D18. Choose finite N from C_* and then
solve for a positive beta. This proves D18. Extend the law after an honest
stop only to define the tube event, with an admissible bounded drift and
stable row; the completion argument concerns the actual pre-stop path.

For sigma>1 this proof does not extend: bounded adverse drift can change
a velocity of size R in order R/B_* operational time, shorter than
R^sigma. The annular compensated costs then have size R^(1-sigma), whose
geometric sum is finite. No drift-robust CTS theorem in that range is
claimed here. The height/gradient construction in Sections 1--5 remains
valid for all orders.

## 7. Exact native consequence and remaining gate

For the complete native ZBU heights in NHC35, use the same global C0 and
choose `q=C0+1`. The zero own-anchor entrance and the classical limit give
`limsup E U_op<=3T`, independently of B. Fix B and theta first. For
`0<sigma<=1`, obtain the positive CTS constant from D17--18 using this
clock bound, then choose R and H to make D16 and `2K/H` smaller than the
specified failure margin. Finally choose alpha, a legal sufficiently
accurate classical stage, finite mark cells, observation length and the
physical mesh in the inherited order. The full actual original height
along each completed path stays below the same fixed H.

Thus, in dimension one, the same independent spatial-order reversal
argument gives positive-probability spatial meeting even for any chosen
pair of the physical force rules D3. The unscaled gradient occupation
and all original full receiving/material resources are paid on those
ACTUAL forced laws; the original exponential gradient action is O(alpha)
by D15. A bounded physical force is not being treated as a perturbation
of an uncontrolled path.

This does not guarantee phase meeting. In particular, the auxiliary
minimizing drift may oppose the prescribed physical force, and its total
clock is bounded rather than vanishing. The source/gradient bounds remain
physical occupation statements. A new comparison or rigidity argument is
still required to convert this larger family of native experiments into
the full kinetic Hölder estimate.
