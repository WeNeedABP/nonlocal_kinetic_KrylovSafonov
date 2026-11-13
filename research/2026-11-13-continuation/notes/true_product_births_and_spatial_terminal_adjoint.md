# True product births tested by a classical spatial-terminal adjoint

Date: 2026-11-13 UTC. Author: /root/smooth_baseline.
Abbreviation: **SBA**. Version 1.
Status: **CANDIDATE auxiliary source identity and conditional overlap gate;
independent audit requested.** No target resolution is claimed.

## 1. Exact input and law identities

Use MBA v1,
notes/smooth_finite_activity_baseline_and_simultaneous_adjoint_work.md,
exact Git blob 8a54c4ffc99ad05eb74a10a4a251311700104f64.
Its root audit initially has local Git blob
3f9e897d63f669b33953326558b5f1f9b07c55b0; publication/recovery status
of that separate object is recorded by the root index.

Fix MBA's classical j and all its cutoffs before making this calculation.
There are two actual common Markov laws:

- qhat, the smooth finite-activity baseline with a constant stable
  small-mark core;
- qnew=qhat+b, the finite-cutoff adjoint-controlled law.

Both are independent of the initial bit I. Their trajectories,
occupations, exits and semigroups are distinct. Let (X_s,V_s)
in this note have the qnew law, and let tau_j be ITS original-box
true exit. Its pre-exit source receiver is the actual postjump
velocity, even if that velocity causes tau_j.

Let 0<T0<T1<=Theta<=T2 be the fixed buffered times supplied by MBA.
The global classical function U satisfies

    U(s,z)=E_(qhat;s,z) theta(X_Theta),   0<=theta<=1,               (SBA1)

where theta is a smooth spatial terminal function. U remains in
[0,1] on the full phase space. Put D_U=D_theta+e_U.
MBA supplies on qnew

    sup_(s<=Theta) E|U(s cap tau_j,Z_(s cap tau_j))-I|
      +E int_0^(Theta cap tau_j) A_U(s,Z_s)ds <=C D_U.              (SBA2)

The relevant initial distribution is the inherited tagged spatial
law with its common velocity/product structure. It is NOT asserted
that the two color-conditioned phase distributions are identical.

## 2. A literal true-birth receiving estimate

Use MBA's structural Student pair:

    r(y)=c_m <y>^(-m),  m=d+sigma,
    g0(v)=c0 <v>^(-m).

The coefficient c0 is chosen so that

    g0(v)[r(y)+r(2v-y)]dy <= qnew(s,x,v,y-v)nu(d(y-v)).             (SBA3)

Thus J0(v,dy)=g0(v)r(y)dy is a genuine finite product-source
subkernel of the ACTUAL qnew jump measure. It can be marked
by predictable thinning of actual jumps; its total intensity
is g0(V_s)<=c0. There are finitely many marked births on a fixed
horizon. The mirror part is retained when applying even pairing;
it is not dropped from the physical row.

For each fixed bit i and each sender, define
e_i(y)=|U(s,x,y)-i|. Since U is in [0,1],

    e_i(v+w)+e_i(v-w)
       =2e_i(v)+(1-2i)delta_w^2 U(s,x,v).                          (SBA4)

Write j0(v,w)=g0(v)r(v+w). Its even pair is
j_even(v,w)=j0(v,w)+j0(v,-w).
Because e_i>=0,

    int j0(v,w)e_i(v+w)dw
      <=int j_even(v,w)e_i(v+w)dw
       =(1/2)int j_even(v,w)
                      [e_i(v+w)+e_i(v-w)]dw
      <=2g0(v)e_i(v)+C A_U(s,x,v).                               (SBA5)

The last step uses SBA3 and the structural row upper bound.
Every velocity tail remains. Integrate SBA5 on the qnew
pre-exit occupation and use SBA2:

    E_new int_0^(T0 cap tau_j) g0(V_s)
                  int r(y)|U(s,X_s,y)-I|dy ds <=C D_U.            (SBA6)

The formula includes the true receiving value of an exit-causing
marked source jump. It does not replace that value by U at a
projected boundary point.

Equivalently, the marked-jump compensator formula gives

    E_new sum_(marked births S<=T0, S<=tau_j)
                         |U(S,X_S,V_S)-I| <=C D_U,                (SBA7)

with the usual predictable pre-exit indicator in the compensator.
The pre-jump position and post-jump position agree at a velocity
jump. Either equivalent convention may be used; events exactly at
a deterministic T0 have probability zero.

## 3. The exact two-time spatial identity

For a marked birth at time s from x to velocity y, restart the
BASELINE qhat law from (x,y) at that same time and run it to Theta.
All its later jumps and full tails remain. For either initial bit i,

    E_(qhat;s,x,y) |theta(X_Theta)-i|
                         =|U(s,x,y)-i|.                           (SBA8)

This is an equality, not Jensen: theta takes values in [0,1]
and i is a bit. It uses the exact qhat backward value SBA1.
There is no coefficient commutator or reference forcing.

Consequently the complete actual-birth/actual-baseline descendant
error is bounded:

    E_new int_0^(T0 cap tau_j) g0(V_s) int r(y)
       E_(qhat;s,X_s,y)|theta(X_Theta)-I| dy ds <=C D_U.            (SBA9)

SBA9 has two explicit laws. It is NOT a statement that qnew's
ordinary descendants equal qhat's descendants. It is an actual
source-injected cohort: qnew supplies its true birth measure,
and the common qhat Markov family supplies each continuation.
A single selected source switch from qnew to qhat can also be
realized by the ordinary finite-source interlacing construction
on an enlarged state with a switch flag. The averaged measure
in SBA9 is its Campbell-weighted cohort form.

This is what the backward-value structure adds to simultaneous
field work: an old paid receiving value is now exactly a future
SPATIAL decoder error under a named complete actual continuation.
No occupation or posterior has been transplanted between laws.

## 4. A precise overlap gate for the two colored descendant measures

Define finite measures on terminal POSITION by

    mu_i(A)=E_new [1_(I=i) int_0^(T0 cap tau_j) g0(V_s)
               int r(y) P_(qhat;s,Theta)((X_s,y), X_Theta in A)
                                                          dy ds].
                                                                    (SBA10)

Then SBA9 is exactly

    int theta dmu_0 + int (1-theta)dmu_1 <=C D_U.                   (SBA11)

For any finite nonnegative measures mu_0,mu_1, write
omega(mu_0,mu_1)=int min(dmu_0/dm,dmu_1/dm)dm with m=mu_0+mu_1.
The elementary pointwise inequality
theta a+(1-theta)b>=min(a,b), valid for 0<=theta<=1, gives

    omega(mu_0,mu_1)<=C D_U.                                      (SBA12)

Thus a uniform positive lower bound for the overlap of THESE
actual-source/qhat-descendant measures would contradict the
vanishing native budget. A lower bound for a different reference
process, or for the uncolored total measure alone, would not.

The source masses do not vanish merely because of g0. If both
initial bit masses satisfy P(I=i)>=p_*>0 and their supports stay
in one fixed compact set, the structural maximal beta-moment
bound gives, for a sufficiently large fixed L,

    E[1_(I=i)1_(s<tau_j)1_(|V_s|<=L)]>=p_*/2

for all s<=T0 and all sufficiently large j. Here the two error
terms are P(|V_s|>L) and P(tau_j<=T0), each made <=p_*/4.
Therefore

    mu_i(R^d)>=T0 (inf_(|v|<=L)g0(v)) p_*/2>0.                    (SBA13)

The lower constant is independent of the smoothing and control
cutoffs. This proves nonzero colored mass, not overlap. If the
inherited application does not provide the stated p_* and compact
initial support, SBA13 must retain them as additional hypotheses.

## 5. A concrete cutoff test and its limitation

MBA's baseline has the decomposition

    qhat=q0+(qbar-q0)1_(|w|>=rho),  q0=lambda/2.

The added proposal rate is bounded by R_rho=C rho^(-sigma).
In the explicit construction, the event of no added proposal
on an interval of length h has probability exp(-R_rho h),
independent of the additive stable driver. Thus, for nonnegative
terminal tests, its complete transition kernel dominates

    P_qhat(s,z;t,.) >= exp(-R_rho(t-s)) P_q0(t-s,z,.).             (SBA14)

No derivative estimate for qbar is used. A usual fixed-compact
minorization of the additive stable kinetic kernel consequently
yields an overlap bound of the form

    omega(mu_0,mu_1) >= c exp(-C rho^(-sigma))                     (SBA15)

after restricting births to fixed compact sender and receiver sets
with nonvanishing mass and using the fixed future buffer.
SBA15 here is a conditional use of that elementary stable-kernel
minorization; its complete source-born proof is being developed
separately. The exact identity and upper gate SBA1--13 do not
depend on that unfinished lower-bound proof.

The central limiting issue is already explicit. The native
construction only pays its core replacement using

    e_W >= C ||D_v^2 W_j||_infinity rho^(2-sigma),                 (SBA16)

as a sufficient choice of error allowance. This is an upper-error
estimate, not a lower bound on the actual error. No quantitative
uniform relation between the individual Hessian, j and alpha is
available. In the required order j->infinity at fixed alpha,
the permissible rho can tend to zero arbitrarily fast.

Even if an individual Hessian were bounded independently, using
the displayed estimates with rho->0 produces a polynomial
error allowance, whereas the explicit lower bound in SBA15
decays exponentially in rho^(-sigma). For every a,C>0,

    rho^a exp(C rho^(-sigma)) -> infinity as rho->0.               (SBA17)

Thus the displayed no-proposal minorization, combined solely
with the available core-error estimate, does not supply a
uniform contradiction. This is a limitation of that lower-bound
method and those estimates. It does not prove that actual
qhat overlap vanishes, or that every sharper comparison fails.

## 6. Next concrete action

Prove a lower bound for the actual measures SBA10 that remains
positive uniformly as rho and the phase mollifier disappear,
or prove a controlled positive lower bound whose deterioration
is paid by a stronger actual core-error estimate. The positive
color masses SBA13 and exact future-spatial identity SBA9 are
available; neither substitutes for the missing overlap.

A competing route is a bounded source test potential whose
full generator pays the centered U curvature on the UNCHANGED
qhat law. That would remove the two-law source/continuation
distinction. It still needs a uniform spatial communication
mechanism. The authoritative target remains unresolved.
