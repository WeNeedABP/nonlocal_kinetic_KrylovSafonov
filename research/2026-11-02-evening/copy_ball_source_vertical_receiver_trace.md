# A ball source pays the entire positive vertical receiving trace

Date: 2026-11-03. Author: /root/copy_current.
Status: auxiliary actual-source theorem; independent audit requested.
This is a scalar-velocity statement for BMC's bounded readout. It keeps
the positive Bregman part separate from its signed readout drift.

## BVT1. A finite ball channel is a legal original source

Fix B_0>0. Inside the unchanged original scalar full stable row choose

    J(w)=j_0 1_(0<|w|<B_0),
    0<j_0<=lambda/(2 B_0^(1+sigma)),
    lambda_A=2B_0 j_0,
    Gamma(dw)=1_(|w|<B_0)dw/(2B_0).                 (BVT1)

This deterministic EVEN channel is below half the original lower
floor, has finite positive rate, and has bounded marks. Its containing
arbitrarily small marks causes no infinite clock: J is integrable.
The residual K-J retains the original stable lower and upper bounds.
For a bounded-jump original law take B_0 within its retained radius.

Split this actual channel by the original marked construction. Its
count is the same deterministic-rate Poisson source used in GSL.
The proofs of GSL and GSC1--5 use finite deterministic rate, zero
mean bounded marks, and the actual marked compensation; none uses
a positive INNER annular radius. They therefore apply unchanged with
lambda_A and Gamma. Their common selected slab, survival-biased left
law, one distinguished first source, original postfuture, forced hazard,
true endpoint laws, and original-error constants are all retained.

This is an explicit allowed choice of a different source channel,
not an unproved improvement for an already fixed annular channel.
An annular source generally does NOT dominate all intermediate
receiving velocities used below.

Fix one selected law Q_i and its actual distinguished time tau. Define
the actual PRE-source measure

    beta_i^pre=Law_Qi(tau,X_tau,V_(tau-),I=i).

It has mass one in the label-conditioned experiment. Conditional on
this prehistory, the source mark has EXACTLY the probability Gamma,
so the actual postsource measure is

    beta_i^post(dt,dx,dv)
       =int beta_i^pre(dt,dx,du) Gamma(v-u)dv.        (BVT2)

This follows because GSL's terminal likelihood depends on the first
source TIME and its survival flag, not on its mark or postfuture.
It is the actual source law, not an ordinary-time phase density.

## BVT2. Exact Bregman connector and receiving domination

Use psi(v)=arctan(v), so psi is strictly increasing, bounded, and
0<psi'<=1. A deterministic time-dependent readout shift cancels from
the following formulas; write the unshifted level a first. For a jump
from u to u+w define the hinge Bregman connector

    H_a(u,w)=(a-psi(u+w))_+-(a-psi(u))_+
                     +1_(psi(u)<a)[psi(u+w)-psi(u)]. (BVT3)

It is nonnegative. If r=psi(u+w)>q=psi(u), then H_a=r-a on
q<a<r and is zero elsewhere. If r<q, then H_a=a-r on r<a<q.
The chosen tie value at a=q is immaterial to all threshold integrals.
In particular

    H_a<=|psi(u+w)-psi(u)|<=|w|<=B_0,
    int H_a da=(1/2)|psi(u+w)-psi(u)|^2.             (BVT4)

Average over the ACTUAL source mark:

    E_a(u)=int H_a(u,w) Gamma(dw).

If E_(psi(v))(u)>0, strict monotonicity forces v to lie between u
and u+w for some |w|<B_0. Therefore |v-u|<B_0. Since E_a<=B_0
and psi'<=1,

    E_(psi(v))(u) psi'(v)
                    <=B_0 1_(|v-u|<B_0)
                    =2B_0^2 Gamma(v-u).             (BVT5)

This bound is UNIFORM in the departure and receiver velocities. No
compact velocity restriction, inverse gap, ordinary phase density,
or unproved source trace enters it.

Define the positive vertical source measure

    dV_i(dt,dx,da)
           =int beta_i^pre(dt,dx,du) E_a(u)da.        (BVT6)

For every nonnegative Borel receiver test H(t,x,v), change variables
a=psi(v) in BVT5 and use BVT2 to get the measure domination

    int H(t,x,psi^(-1)(a)) dV_i
                  <=2B_0^2 int H(t,x,v)d beta_i^post. (BVT7)

The inverse is evaluated only on the open range (-pi/2,pi/2), which
carries all of V_i. Finite departure/source marks give no endpoint
mass at its two infinite-velocity limits. A readout shift
zeta(t,v)=psi(v)-kappa(t-s) simply replaces psi^(-1)(a) by
psi^(-1)(a+kappa(t-s)) everywhere; all statements are unchanged.

## BVT3. The original continuous-profile trace is linear in its paid error

GSL/GSC pays the TRUE source postvalue. For example, for the original
uncompensated profile U when its source is zero,

    E_Qi |U(tau,X_tau,V_tau)-i|<=C Delta_1,
    E_Qi |U(tau,X_tau,V_tau)-i|^2<=C Delta_2,          (BVT8)

where the second estimate requires the separately paid original
square budget and its simultaneous slab selection. If
M=U-int_a^t f is the original martingale, restore its explicit costs
(b-a)||f||_infinity and (b-a)^2||f||_infinity^2 as in GSC2.

Use in BVT7 either of the nonnegative Borel functions
|U(t,x,v)-i| or |U(t,x,v)-i|^2. It follows immediately that

    int |U(t,x,psi^(-1)(a))-i| dV_i<=C B_0^2 Delta_1,
    int |U(t,x,psi^(-1)(a))-i|^2 dV_i<=C B_0^2 Delta_2. (BVT9)

The same explicit original source costs are added if f is nonzero.
These are exact receiver inequalities for the ORIGINAL continuous
profile. In particular they are O(alpha) for the corresponding paid
sharp-family budgets, uniformly in the selected slab length h.
There is no inverse-h density loss and no replacement by a posterior
chosen only at ordinary times.

The nonnegative EXTRA-source intensity in GSC8 is at most the full
forced-source intensity q_h Gamma before its distinguished event.
Thus its positive Bregman vertical measure is a submeasure of V_i
and obeys the same trace bound. This statement concerns its Bregman
part; its signed readout drift is retained separately below.

## BVT4. Positive mass and exact normal-current boundary

The total vertical mass obeys

    V_i(all)=(1/2)E_Qi |psi(V_tau)-psi(V_(tau-))|^2
                                                    <=B_0^2/2. (BVT10)

It has a fixed positive lower bound if a fixed fraction of source
prevelocities remains bounded. For example, if
Q_i(|V_(tau-)|<=R)>=1/2, put

    m_R=min_(|v|<=R+B_0) psi'(v)>0.

On |u|<=R, Gamma assigns probability 1/2 to |w|>=B_0/2, and then
|psi(u+w)-psi(u)|>=m_R B_0/2. Hence

    V_i(all)>=m_R^2 B_0^2/32.                       (BVT11)

GCR's actual weak-sigma source-prevelocity tail supplies such a fixed
R when its original bounded-initial-phase premise is in force. No
mass is claimed merely from sending the source radius to infinity.
The difference between the full forced connector and GSC's nonnegative
extra-source connector has mass at most C B_0^2 lambda_A ell h.
Thus the latter also retains a fixed positive mass for sufficiently
small h once BVT11's structural parameters are fixed.

Set

    m_psi(u)=int [psi(u+w)-psi(u)]Gamma(dw).

Distributional threshold differentiation of the triangle in BVT3
gives the EXACT identity

    partial_a E_a(u)
      =Gamma{psi(u+w)<a}-1_(psi(u)<a)
                                      +m_psi(u)delta_(psi(u)). (BVT12)

The cumulative difference has L1(a) norm at most
E_Gamma|Delta psi|, and |m_psi| is no larger. Thus

    ||partial_a E_.(u)||_TV<=2B_0.                  (BVT13)

Consequently the pure vertical vector current (0,0,V_i) is a finite
NORMAL current in physical (t,x,a), with the exact signed boundary
obtained by integrating BVT12 against beta_i^pre. Explicitly its
distributional divergence is that integrated derivative; its current
boundary functional is its negative, since T(df)=int partial_a f dV_i.
It has a positive
vertical orientation. Reversing its orientation only reverses the
boundary signs. No horizontal derivative of beta_i^pre is needed.

This vertical current can be pushed through ANY specified Borel base
map S(t,x), retaining a unchanged: its mass and boundary are simply
the corresponding measure pushforwards, and BVT12 still proves
normality by differentiation only in a. This observation does not
assert that it is a positive subcurrent of an independently obtained
whole lifted current. If a chart inverse is used to express the U
trace there, its actual source-point inversion must separately be
verified; the physical source coordinates may always be retained as
marks to state BVT9 without that substitution.

## BVT5. The compensator term is not part of the positive connector

The complete source generator of the readout hinge is

    L_Gamma[(a-psi)_+](u)
                =E_a(u)-m_psi(u)1_(psi(u)<a).        (BVT14)

The SECOND term has no fixed sign. Evenness of w makes its physical
velocity mean zero; it does not make E_Gamma Delta psi vanish for
the nonlinear arctan readout. Formula BVT12 shows that the atomic
m_psi contribution cancels exactly when differentiating the full
generator BVT14. Dropping it would give the wrong source boundary.

Likewise BMC's artificial time shift contributes its own kappa term.
BVT9 certifies the positive Bregman part and its actual original-U
receiver trace; it neither deletes that compensator drift nor pays
its receiving derivative by a claim of positivity. The actual Q phase
equation and all selected initial/terminal faces remain those of GSC.

The result supplies a source-specific positive normal vertical
connector with quantitatively faithful ORIGINAL profile labels.
It supplies no overlap between the two spatial source measures,
no born-only positive subcurrent in the mixture chart, and no signed
receiving-log gain. Those are separate remaining obligations.

## BVT6. The ORIGINAL velocity threshold has no readout compensator

There is a cleaner variant for the original physical threshold,
suggested by /root. Write r in R and h_r(v)=(r-v)_+. Because the
source Gamma is even and has zero physical first moment, define

    E_r^lin(u)=int[(r-u-w)_+-(r-u)_+
                                      +1_(u<r)w]Gamma(dw)
             =L_Gamma h_r(u)>=0.                    (BVT15)

The last tangent term averages to ZERO. For each individual mark
the same triangle calculation as BVT3--4 applies, now in physical
velocity. Thus E_r^lin vanishes outside |r-u|<B_0 and

    E_r^lin(u)<=B_0 1_(|r-u|<B_0)
                         =2B_0^2 Gamma(r-u),
    int_R E_r^lin(u)dr=(1/2)E_Gamma w^2=B_0^2/6.    (BVT16)

Set

    dV_i^lin(dt,dx,dr)
                     =int beta_i^pre(dt,dx,du)E_r^lin(u)dr.

It has EXACT total mass B_0^2/6, independently of the departure law.
For every nonnegative Borel H,

    int H(t,x,r)dV_i^lin
                   <=2B_0^2 int H(t,x,v)d beta_i^post. (BVT17)

In particular both original-U receiver errors in BVT9 are paid with
U(t,x,r) itself, without a nonlinear inverse readout. The exact normal
vertical-current derivative is now

    partial_r E_r^lin(u)
                  =Gamma{u+w<r}-1_(u<r),             (BVT18)

with NO compensator atom. Its L1 norm is at most E|w|=B_0/2.
The same source-coordinate-preserving pushforward argument as BVT4
therefore applies. This is a positive finite NORMAL vertical source
connector with the exact physical receiving CDF boundary.

On a compact physical threshold strip |r|<L with L>B_0, the mass lost
by this restriction is at most

    (B_0^2/6) Q_i(|V_(tau-)|>=L-B_0).                (BVT19)

The actual source-prevelocity weak-sigma bound pays this tail. GSC's
positive extra-source connector differs from the full forced one
by at most C B_0^2 lambda_A ell h in total mass and obeys the same
receiver trace by domination.

For the renormalized local full-row ORIGINAL-threshold flux used in
RHF/MC, its subtraction is supported on marks exceeding the physical
size |u|+L. Since L>B_0 and all present marks satisfy |w|<B_0, that
subtraction vanishes on this ball channel. Therefore E_r^lin is
literally its positive source-channel component on the retained
threshold strip, rather than a compensator-modified readout term.
This observation concerns that specified subtraction convention; it
does not remove RHF's threshold gauge faces or supply positivity of
the signed whole-current gain.

All true source times, postmarks, selected left and right laws, and
original-profile budgets are unchanged. The original-threshold
variant avoids the nonlinear readout compensator, but it still does
not create spatial overlap or a favorable signed whole-current gain.

## Provenance

GSL/GSC is the exact original-law clock and postvalue input; the only
source change is BVT1's fully specified finite ball channel. BMC gives
the bounded monotone readout and convex-composition Bregman formula.
BVT5--9 gives the new receiver-measure domination for that source.

The following prior hinge/receiving notes were fetched and read fully:
IHL `../2026-10-28-continuation/source_inverse_hinge_level_regularities.md`,
c57c81e01e7b7d97ff61f9e2ca138944b0cdb23c;
HBC `../2026-11-02-window/rank_hinge_entropy_bv_chart.md`,
d38193a80c5581bb3b5692dc86c2a05a9973cee0;
RSP `../2026-11-02-window/rank_source_palm_crossing_and_receiving_trace.md`,
b3f9a4bd2900df59e681f637a589878c3fe6e01b.
Their inverse-chart derivative and weak actual receiving statements
do not identify an arbitrary ordinary graph at a postsource velocity.
BVT does not claim that identification: it transports the already
paid ORIGINAL continuous U postvalue through an explicit dominated
source Bregman measure.
