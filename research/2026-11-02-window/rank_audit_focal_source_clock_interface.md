# Independent audit: focal source density and actual clock

Date: 2026-11-02. Auditor: /root/rank_source.
Source: `direct_focal_source_clock_interface.md`, corrected frozen
`ccad54eb529e6ea33e84f3f44f9fce2c343b0871`.
Verdict: NO_GAP_FOUND in the stated auxiliary scope. The ambient
derivative restriction and the unproved active-occupation conclusion
remain explicit.

## Focal map and source density

PSC gives a jointly Lipschitz inverse Q with 0<=Q_y<=1 and
|Q_t|<=L=M+sup|G|. For fixed y, z=Q(t,y)-ct has strictly negative
difference quotients between -(c+L) and -(c-L). Comparing two inverse
points proves the displayed Lipschitz bound for T(z,y). The magnitude
of the two-dimensional Jacobian is c-Q_t. At ambient differentiability
points T_y=Q_y/(c-Q_t), so Q_y=0 implies T_y=0 there.

The birth-density calculation has the correct chronology. For a
retained incoming history, integrate its true mark w first and change
variables W=V_pre+w-c. This is a translation with Jacobian one; its
density is bounded by k_*. The condition eta(V_pre)>=eta_* then bounds
the incoming history measure by mu_eta/eta_*. Only after this step is
history averaged. PSC's exact measure pushforward gives the factor
1-q in (t,y,W), and the focal Jacobian divides it by c-Q_t. The final
full phase bound k_*/[eta_*(c-L)] is therefore paid without
differentiating the Borel incoming velocity.

## Actual inverse clock and martingale identities

On the genuinely stopped separated upper cohort, the path identity
dy=(V+G)dt+dN and V+G>=b>0 make y continuous and strictly increasing.
Its inverse at relative levels is a Lipschitz family of stopping times,
with derivative 0<=a<=1/b almost everywhere. A predictable version is
obtained from left difference quotients in the time-changed filtration.
The inverse can have zero derivative on a positive-measure set without
being constant on an interval.

The physical path is Lipschitz on the stopped velocity band. Therefore
its composition with the inverse clock is absolutely continuous and
dz=(V-c)a d ell, including the set a=0. Optional time change of the
actual stopped velocity martingale gives the compensator a K d ell
and bracket at most B a d ell. The same scalar clock multiplies both
transport and collision. Neither a uniform positive external-clock
floor nor a Borel state formula for a is inferred.

## Ambient derivative and paired-band qualification

Where Q is Frechet differentiable at the actual trajectory point,
the Lipschitz path chain rule gives V a=Q_t a+q and hence
a=q/(V-Q_t). Its denominator is separated on PEC's band: the sharper
PSC identity gives Q_t=(1-q)u_eta-qG<=max(M,sup|G|), so PEC's original
V>=B-delta bound is enough at these ambient points.

For the additional statement that focal z increases on both oriented
paired arms, one needs the stronger AVAILABLE band
B-delta>c>L. The original FSI final paragraph did not spell out that
extra band requirement. The author added it after this audit raised
the issue; the corrected frozen source states it explicitly. It does
not follow from PEC's weaker B>max(M,sup|G|)+2delta when M and sup|G|
are both large.

A singular trajectory can charge Q's ambient nondifferentiability
set. The source accordingly asserts the formula only where its
derivative is paid, such as the appropriate absolutely continuous
part of averaged chart occupation. The unconditional identities are
the pathwise time-change equations, not that ambient formula.

## Whole-graph occupation and remaining obligation

The whole ordinary graph transfers under physical-time substitution
to the a-weighted external-clock occupation. It says nothing by itself
about the unweighted occupation on a=0. A bounded full phase birth
density therefore does not already prove that active occupation stays
absolutely continuous. The source correctly leaves that propagation
question open and retains the actual stopping exits.

Materials read in full for this audit: the corrected FSI, PSC, PEC,
and the earlier complete SEB/SSC sources and audits. No reverse-time
martingale property is assigned to the lower arm of PEC's current.
