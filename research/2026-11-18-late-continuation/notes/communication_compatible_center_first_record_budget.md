# Compatible stable-center first records: exact candidate payment and clock cost

Date: 2026-11-18 UTC. Author: `/root/communication`.
Identifier: **PRM31**, version 2.
Status: proved actual-law first-record proposition, including the
finite-grid frozen-offset source policy without unique minimizers.
It gives no same-physical-time overlap and does not remove an
original-source exit hypothesis.

Version 1, blob `7bde8cdd5f696a6f29d2c16726509e400083e5b8`, is
preserved in `versions/communication_compatible_center_first_record_budget_v1.md`.
Version 2 makes A>=0 explicit and adds the finite-grid source
extension in Section 5. Sections 1--4 retain their original PJL scope.

This combines PJL31's new stable-center law with the already proved
DRS30 first-record construction. The complete source PJL31 v1 is
`alternative_compatible_proximal_stable_center_lift.md`, blob
`c7da0f088d80487d78b0c9a22d7ed1aefdfc5998`. Its full content was read.
The exact first-record source is DRS30,
`communication_survivor_potentials_and_scalar_retry_rate.md`, blob
`eeb1c8c3e478c25bdba8483f2faed0f543e1c34a`; the same experiment and
constants are restated in RTB31 v1,
`1d6941e6cf4c455ff34e16eb791e6a6266a8f81c`.

## 1. The new actual law and one honest accepted record

Work in d=1. Fix focus T_*, penalties delta,b>0, and

    Q_t(x,c;y,v)
       =[x-y-(t-T_*)(c-v)]^2/(2delta)+b(c-v)^2,
    U=inf_(y,v)[h(t,y,v)+Q_t(x,c;y,v)].                  (PRM1)

Use an existing actual kinetic CENTER law X'=C whose original
predictable even row is

    q(t,X,C,w)=k(t,Y,V,w),       lambda<=q<=Lambda,

where (Y,V) is a true selected minimizing phase in the precise
regularity/source scope of PJL31. This is not the Brownian fan,
and it is not assigned the old CPB common row. Different colors
may have different q, all within the same bounds.

The source upper constant A used below is nonnegative; if necessary
replace an upper constant by its positive part. This ensures the
same terminal budget also bounds every earlier stopped height.

At an actual center mark w the literal same-penalty receiver is
`(Y,V+w)`, and the nonnegative gap satisfies

    h(t,Y,V+w)+Q_t(X,C;Y,V)
                        =U(t,X,C+w)+G_w.                (PRM2)

All quantities before the receiving U use the TRUE prejump sender.
PJL proves the full original-row generator identity and pays all
inner and outer gaps; no receiving row is refitted.

Let theta be the first ACCEPTED tag of any predictable finite-rate
channel, with acceptance measurable at that real receipt using its
own observed record and an independent coin. Stop additionally at
the original source exit and at a fixed horizon s+h. If no accepted
record occurs first, retain the literal nonnegative terminal U.
Then the same stopped PJL ledger gives

    E[1_(accepted){h(theta,Y_-,V_-+w)+Q_theta}]
                       <=E U_s+A h                     (PRM3)

for a probability population. For an unnormalized selected population
of mass r, the right side is `B=integral U_s dmu+A r h`.

Here is the exact accounting, which avoids spending the height and
gap budgets twice. The nonnegative realized sum of all gaps through
the honest stop has compensator integral int qG nu dt. Equivalently,
localize and compensate this finite-variation jump sum in the PJL
identity. It gives

    E[U_stop+sum_(s<r<=stop)G_(Delta C_r)]
                                      <=integral U_s dmu+A r h.
                                                               (PRM4)

The selected last gap is one term of that positive sum, and (PRM2)
is exact. Hence (PRM3) follows. Every rejected tag and every untagged
gap remains in the sum. This argument applies to multiple legitimate
retry stages too, with the real total horizon and one final own-law
stop. It does not reset the source budget after each rejection.

The gap sum is well defined in the stated classical PJL scope:
G_w=O(|w|^2) near zero, and its full outer integral has the original
sub-sigma growth bound. The localized nonnegative passage or its
explicit original source exit is retained as in PJL.

## 2. DRS applies to the center laws, with its true physical clocks

At a common deterministic time s select from each color equal mass r
in |X_s|<=R, |C_s|<=M_0. Assume the chosen finite prequiet center
region is inside the LIVE original source region at its true
minimizers, as required in RTB. This assumption can be checked at
a classical finite stage from its actual boxes; it is not inferred
merely from an unweighted probability of exit. No record after a
source exit is retained.

Use stage length h and put

    a_q=(4C_max h)^(1/sigma), M=M_0+a_q, Q=R+hM,
    C_*>=max(4M,4R/h+2M,2Q/ell).

Before the first tag, on the predictable prequiet gate, reserve the
true center landing channel

    j(c)dc dt=b_tag c^(-1-sigma)dc dt,
    b_tag=2^(-1-sigma)lambda,     C_*<=c<=2C_*.

Let k_tag=int j(c)dc. The actual center laws satisfy exactly the
DRS hypotheses X'=C and an even stable row with uniform bounds.
The real first-record label is

                         beta=X_theta-(theta-s)c.

Their projected record laws have the common minorant

    eta(d beta,dc)=(3r b_tag/8)c^(-2-sigma)
       1_(C_*<=c<=2C_*)1_(-R-hc/2<=beta<=-R)d beta dc,

    m=eta(1)=(3r b_tag h/16)
                         [(1-2^(-sigma))/sigma] C_*^(-sigma)
             =(3/16) r h k_tag.                        (PRM5)

Retain this minorant from each ORIGINAL first-record law using its
own record's Radon--Nikodym acceptance probability. The two receipt
times are not synchronized. They lie in the real interval [s,s+h],
and their joining over eta retains `|theta_0-theta_1|<=min(h,ell)`.

Applying (PRM3) to those retained records gives

    integral [h_i(theta_i,Y_i,V_i+w_i)+Q_i]dPi_i<=B_i.
                                                               (PRM6)

In particular the normalized own-field candidate height is bounded
by B_i/m. The cost of normalizing the rare record has not vanished.

## 3. Its exact metric geometry has a better separate normalization

At a prejump sender define

    d_i=C_--V_i,
    e_i=X-Y_i-(theta_i-T_*)d_i,
    Q_i=|e_i|^2/(2delta)+b|d_i|^2<=U_-.                (PRM7)

The actual center lands at c=C_-+w_i. Its literal original-field
candidate lands at v_i'=V_i+w_i=c-d_i. Therefore

    Y_i-(theta_i-T_*)v_i'
                 =[X-(theta_i-T_*)c]-e_i
                 =[beta+(T_*-s)c]-e_i.                (PRM8)

Thus paired center records with the same (beta,c) have candidate
focused intercepts differing ONLY by e_1-e_0 and candidate velocities
differing ONLY by d_1-d_0. The large receiving c and the individual
receipt times cancel exactly in (PRM8).

There is also a useful rate cancellation for this geometric error.
First-point compensation and Q_i<=U_- give

    integral Q_i dPi_i
       <=k_tag E integral_s^(s+h)1_(live,prequiet,no prior tag) U_t dt
       <=k_tag h B_i.                                  (PRM9)

The last inequality is the ordinary nonnegative stopped-U bound
at each physical time. It does not assign the source to a future
quiet conditional law. Combining (PRM5) and (PRM9),

    (1/m)integral |e_i|^2dPi_i
                                   <=(32/3)delta B_i/r,
    (1/m)integral |d_i|^2dPi_i
                                   <=(16/3)B_i/(b r).  (PRM10)

Unlike the normalized candidate HEIGHT B_i/m, these mean-square
metric errors have no growing C_*^sigma factor. The common-label
joining has the same marginals, so its pairwise squared errors are
bounded by twice the sum of (PRM10). One may choose b large and
delta small after fixing the finite record stage to make the true
candidate phases arbitrarily close to its common focused
characteristic, without an additional geometric normalization loss.

The entrance values must actually be uniform when those parameters
vary. For example an initial true anchor used as the zero-penalty
competitor gives U_s<=h(s,X_s,C_s), independently of b,delta. An
entrance selected under a different parameter-dependent law is not
silently reused; each new experiment needs its own stated entrance.

## 4. What remains in the sharp comparison

Equations (PRM6)--(PRM10) are actual candidate-receiver estimates,
not statements about a Gibbs mean or a completed noncontact point.
They also do not give a common physical receipt time. Making b,delta
arbitrarily favorable does not reduce the genuine lag
`|theta_0-theta_1|` in DRS.

If one uses a height cutoff H to retain a fixed fraction of this
common minorant, the available Markov estimate asks for H of order
`(B_0+B_1)/m`. At fixed R,M,h, the prescribed small lag ell requires
C_* of order at least ell^(-1), so this sufficient height budget
grows like ell^(-sigma). A sharp small-alpha time comparison gains
only a constant multiple of log(1/ell) at first order in alpha.
The displayed estimates therefore do not close that clock-versus-
height comparison by merely taking ell small. This is a limitation
of those sufficient estimates, not a lower bound on actual errors.

The same-law realized-gap accounting (PRM4) remains valid in a
genuine longer retry construction. It must retain that construction's
actual waiting time, stopping rule and physical lag distribution.
No Gaussian fan, full phase density, or old immutable-tag law is
imported to the new selected-row center processes. DTO31's actual
singular phase examples in the general stable-row class are one
reason why ordinary center-density overlap cannot be assumed here.

The established additions are the single stopped budget for literal
candidate heights, the exact focus-intercept cancellation, and the
uniform geometric normalization (PRM10). The remaining new action
is a source-sensitive physical-clock/accepted-height estimate on
these same center laws, or a true simultaneous center communication
theorem with all gap and exit costs included.

## 5. Finite-grid frozen offsets remove the unique-minimizer premise here

The full source FGP31 v1 was read:
`alternative_finite_grid_proximal_source_policy.md`, blob
`59909132c80859bcce905926f3fe321d0df8031c`.
Its actual finite-grid construction gives a second, nonsmooth-
envelope input to the first-record argument above. No continuum-grid
limit is needed for this extension.

At deterministic grid times choose a rational eta_k-minimizing offset
pair (a_k,d_k). Freeze it until the next grid time and run the actual
ORIGINAL smooth-field kinetic row at

    Y_t=X_t-a_k-(t-T_*)d_k,
    V_t=C_t-d_k.

Then Y'=V on that segment, and a center mark w is the literal
original velocity mark V to V+w. The comparison center is continuous
across every grid reselection and satisfies X'=C throughout. FGP
constructs this law by finitely pasting its all-birth continuous-row
families, not by assuming a well-posed arbitrary Borel composition.

The live height is now

    H_t=h(t,Y_t,V_t)+Q(a_k,d_k)>=0,
    Q=|a_k|^2/(2delta)+b|d_k|^2.                         (PRM11)

It need not be the instantaneous infimum U between grid times.
At each reset, H_new=H_old+eta_k-D_k with D_k>=0. The full FGP
source formula, including its genuine receiving curvature and reset
drops, gives a budget of the form

    E H_stop+E sum D_k+E integral [R+(lambda/4)A_h]dt
         <=integral U_s dmu+A_epsilon r h+r sum eta_k=:B_grid.
                                                               (PRM12)

The sum includes the initial near-minimization tolerance and every
permitted reselection tolerance in the fixed stage. One may instead
start from the actual H_s and sum only later tolerances. Honest
source exits, receiving overshoots and exits at a grid reset use
FGP's literal height convention. In particular a local source is
not silently extended by this notation.

On each segment the actual comparison row is q_h from FGP, whose
fixed bounds are

             lambda_*=lambda/2,
             Lambda_*=Lambda+lambda/2.                 (PRM13)

Apply DRS with THESE bounds and their actual stable maximal constant.
Thus b_tag=2^(-1-sigma)lambda_*, and the mass relation
`m=(3/16) r h k_tag` remains exactly unchanged. The same LIVE
prequiet/source-domain premise in Section 2 is required for the
selected AUXILIARY phase on every segment and after any grid
reselection. Center prequiet coordinates alone do not imply it.

A true tagged receiving time almost surely differs from every
deterministic grid time, because its compensator has a dt factor.
At that receipt, using the OLD frozen offsets and the literal
original velocity receiver, one has simply

                h(theta,Y_-,V_-+w)+Q=H_theta.           (PRM14)

There is no missing minimization gap in this identity: no reset
has been performed at the random receipt. Optional stopping in the
SAME full budget (PRM12) therefore gives

    integral [h(theta,Y_-,V_-+w)+Q]dPi<=B_grid.           (PRM15)

All earlier grid drops retain their favorable sign. This is the
finite-grid replacement of the realized-gap proof (PRM3)--(PRM4).

Moreover Q<=H_pre at every live time. First-point compensation
therefore gives exactly the old geometric estimate, with the new
budget:

    integral QdPi<=k_tag h B_grid,
    (1/m)integral |a_k|^2dPi<=(32/3)delta B_grid/r,
    (1/m)integral |d_k|^2dPi<=(16/3)B_grid/(b r).        (PRM16)

The candidate receiving focused intercept is

    Y-(theta-T_*)(V+w)
                       =beta+(T_*-s)c-a_k,              (PRM17)

so the same matched-label geometry holds. Grid reselection changes
the actual offset but not the algebra at the observed receipt.
The normalized own-field height is still bounded only by B_grid/m
from this source calculation, and the two real receipt times retain
the same DRS lag. No endpoint clock has been reset by the policy.

Thus the center first-record theorem and its favorable metric-rate
cancellation now have a finite-grid actual-law realization with
no unique or differentiable proximal selector, no Gibbs barycenter,
and no completed noncontact image. It still gives asynchronous
records, not common same-time occupation. The physical clock and
accepted-height comparison in Section 4 remains the open step.
