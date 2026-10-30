# One common continuous state row preserves the sharp bit at every stopping time

Date: 2026-10-30. Author: `/root/scalar_defect`.
Status: new auxiliary construction; author reconstructed; independent audit
requested. The complete ancient two-anchor sharp family is retained.
This is not scalar forward closure. Full un-stopped curvature and energy
after a rare branch-exit event are not asserted.

The improvement is precise: CER used two explicit rows selected by the
initial bit. Here ONE deterministic continuous state-row formula, independent
of that bit, has two simultaneous capped-deficit supermartingales. They
give the actual optional-deficit bound needed for capped receivers without
claiming a small total-variation source for the entire unclipped field.

## CSO1. Exact field, common row, and statement

Use the full STF/STE/MRP ancient sharp field, written in reflected forward
convention as U_alpha(t,x,v)=u_alpha(-t,-x,v), t>=0. Retain its exact
same-time modulus, both original anchors, and prescribed common-receiver
tagged initial law, with positive tag masses, fixed beta moment and
E|U_alpha(0,Z0)-I|<=C_init alpha. Put

    m=(lambda+Lambda)/2, a=Lambda/2,
    F_alpha=clip_[0,1]U_alpha,
    gamma_alpha(t,z)=1-2F_alpha(t,z),
    m0(w)=min(1,|w|^2), H(r)=max(-1,min(1,r)),
    kappa=1/4, eta(t)=(1+t)^(-1).

Define, at every nonzero mark,

    q_alpha(t,z,w)
      =m-a H(gamma_alpha(t,z) D_w U_alpha(t,z)
                                    /(alpha eta(t)m0(w))).       (CSO1.1)

This formula does NOT contain I. It is increment-even, continuous in
(t,z) for each fixed mark, and satisfies

    lambda/2<=q_alpha<=Lambda+lambda/2.                          (CSO1.2)

There exists one conservative actual law Q_alpha on [0,infinity), from
the unchanged tagged initial probability, with the EXACT deterministic
state multiplier q_alpha, kinetic transport X'=V, zero continuous
velocity covariance and zero symmetric-truncation drift. Uniqueness or
a common Markov transition selection is not claimed.

For i=0,1 define

    Y_i(t)=i+(1-2i)U_alpha(t,Z_t),
    C_i(t)=min(Y_i(t),kappa),
    c_src=(a/4)int m0(w)nu(dw).

In the filtration retaining I, BOTH processes

    C_i(t)-c_src alpha log(1+t)                              (CSO1.3)

are class-D supermartingales on every finite horizon. In particular the
selected C_I has a decomposition

    C_I(t)=C_I(0)+N_t+c_src alpha log(1+t)-A_t,               (CSO1.4)

with A continuous, predictable and increasing. On the active branch it
dominates the curvature measure:

    dA_t >=(lambda/4) 1_(Y_I(t)<kappa)
                         int |D_w U_alpha(t,Z_t)|nu(dw)dt.  (CSO1.5)

Let D_alpha(T)=alpha[1+log(2+T)](2+T)^(alpha/sigma), as in AHB. Then,
with constants independent of T and alpha in AHB's small range,

    EA_T<=C D_alpha(T),
    P_Q{sup_(t<=T)Y_I(t)>=kappa}<=C D_alpha(T),
    sup_(theta<=T) E_Q|F_alpha(theta,Z_theta)-I|
                                            <=C D_alpha(T), (CSO1.6)

where the last supremum is over ALL bounded stopping times. For each
fixed T these are O(alpha). The same law and exact row work on all
horizons. Choosing eta=1 instead gives the same fixed-horizon theorem;
the displayed decaying threshold is used to retain a logarithmic
all-horizon positive-source budget.

## CSO2. The branch algebra and simultaneous concavity argument

Write e_i=1-2i and y=i+e_i U. Whenever y<=kappa,

    e_i gamma_alpha >=1-2kappa=1/2.                         (CSO2.1)

This remains true for the possible range overshoots, because F is
clipped in gamma. Put g=e_i gamma_alpha and delta=alpha eta(t)m0(w).
For any original row k in [lambda,Lambda], and x=e_i D_w U,

    e_i(q_alpha-k)D_w U
       =(m-k)x-a x H(gx/delta)
       <=B|x|-a|x|min(g|x|/delta,1),
    B=(Lambda-lambda)/2=a-lambda/2.

The same elementary parabola estimate as CER, with threshold delta/g,
therefore gives, on y<=kappa,

    e_i(q_alpha-k)D_w U
       <=-(lambda/2)|D_w U|+a delta/(4g)
       <=-(lambda/2)|D_w U|+(a/2)delta.                    (CSO2.2)

The paired generator has an additional factor one half. Integrating
the last error gives exactly c_src alpha eta(t).

The cap phi(y)=min(y,kappa) is concave. Its predictable slope is one
below kappa, zero above kappa, and may be taken in [0,1] at the boundary.
The boundary also satisfies (CSO2.1). Its Tanaka correction is
nonpositive. Thus the unfavorable drift is paid where the cap has
nonzero slope; where the cap is flat, only a favorable concavity
correction remains. The SAME q_alpha works for both caps simultaneously.
No tag-dependent choice of coefficient has been hidden in this argument.

## CSO3. Actual finite-annulus laws and exact full-mark passage

Start from MRP's original actual law with U_alpha(t,Z_t) a true
square-integrable martingale, retaining the prescribed I. On
E_n={1/n<=|w|<=n}, change its predictable multiplier to q_alpha(t,Z_(t-),w),
retaining the old row outside E_n. The positive ratios are uniformly
bounded above and away from zero; the changed rate is finite for each n.
The standard finite-rate likelihood is therefore a true strictly positive
martingale on each fixed horizon, preserves the initial tagged law, and
gives actual Q_n with bounds (CSO1.2). Evenness cancels the finite-annulus
truncation drift. Its likelihood constants are not used to transfer
deficit or curvature estimates.

Under Q_n the exact field Y_i has finite-annulus drift

    (e_i/2)int_(E_n)D_w U_alpha(q_alpha-k)nu(dw)dt.

Apply the semimartingale Tanaka formula to min(Y_i,kappa). Its possible
continuous martingale part also contributes with the favorable concavity
sign. Equations (CSO2.1)--(CSO2.2) yield both supermartingales in
(CSO1.3), with finite-annulus active curvature domination. Direct stable
moments and the deterministic ancient range pay class-D and all needed
localized expectations on each fixed horizon.

The exact q_alpha generator on a compact smooth test is continuous in
(t,z): its paired integrand is bounded by C_phi m0(w), while q_alpha is
continuous at every fixed nonzero w. The omitted generator error is

    C_phi int_(E_n^c)m0(w)nu(dw)->0,

uniformly in state, old control and I. Stable path/control compactness
therefore identifies q_alpha ITSELF in a subsequential actual limit.
This is the same continuous-generator interface as CER, without its
two tag-selected rows.

Both capped supermartingale identities pass using continuity of U_alpha
and the common moment envelopes. For curvature, first multiply by a
continuous cutoff in Y_i supported strictly below kappa, restrict the
marks to one fixed finite annulus, and pass the corresponding
supermartingale. Increasing these cutoffs to 1_(Y_i<kappa) and the
annuli to all marks gives (CSO1.5). This avoids an unjustified passage
through the discontinuous hitting event. Local Doob--Meyer then supplies
A; it is continuous because the capped field has no predictable jumps,
exactly as in TSC3. An additional favorable limiting compensator is
allowed.

Finally diagonalize finite-horizon constructions on the local path space.
The prescribed q_alpha is the same deterministic formula on every
restriction, so it remains identified. Uniqueness of local Doob--Meyer
decompositions makes A consistent. No initial consistency of the chosen
finite-horizon laws or martingale-problem uniqueness is assumed.

## CSO4. Optional deficits and the original spatial classifier

Let O_T=sup_(t<=T)dist(U_alpha(t,Z_t),[0,1]). AHB's exact-gauge estimate
applies to this actual law with its own fixed stable interval:

    ||O_T||_2<=C D_alpha(T).

Since C_I>=-O_T, (CSO1.4) gives

    EA_T<=E C_I(0)+c_src alpha log(1+T)+EO_T
                                               <=C D_alpha(T).

For 0<b<kappa let tau_b be the first time C_I>=b, including time zero
if appropriate, and use tau_b wedge T for optional sampling. On the
event that this level is hit by T the capped deficit is at least b;
on its complement it is at least -O_T. Thus optional sampling bounds
P{sup_(t<=T) C_I(t)>b} by the same initial/source/overshoot numerator
divided by b. Let b increase to kappa. This also covers a supremum
attained only as a left limit before a downward jump. With
E_T={sup_(t<=T)Y_I(t)>=kappa}, one obtains

    kappa P(E_T)<=E C_I(0)+c_src alpha log(1+T)+EO_T
                                               <=C D_alpha(T). (CSO4.1)

For every stopping time theta<=T, pointwise

    clip_[0,1]Y_I(theta)
       <=C_I(theta)+(1-kappa)1_(E_T)+O_T.

Optional sampling once more proves the last estimate in (CSO1.6).
The full unclipped field need not have a paid global BV source under
Q_alpha; no such assertion entered this proof.

Now fix T and mark OLU's fixed globally positive finite channel below
the new stable lower bound. For each of its first n arrivals tau_j,
nonnegativity of the clipped deficit and the stopping-time estimate give

    E[1_(tau_j<=T)|F_alpha(tau_j,Z_(tau_j))-I|]<=C_T alpha.

Summing and compensating directly yields

    E int_0^T 1_(N_(t-)<n)int J(w)
          |F_alpha(t,X_t,V_t+w)-I|dw dt<=C_T n alpha.   (CSO4.2)

There is no terminal source-variation debit in this receiver step.
The field remains the ORIGINAL globally clipped U_alpha, with its exact
sharp modulus and both anchors. The unchanged stable moment and count
tail estimates then give OLU's fixed-s spatial classifier, with the
structural constants for (CSO1.2). Its outer alpha limit has the same
nontrivial readable spatial tag if the original sharp failure family
exists.

## CSO5. Exact gain and remaining debt

The law now has one explicit deterministic continuous state multiplier,
common to both initial populations BEFORE taking alpha to zero, and an
optional near-bit estimate at every bounded stopping time. It retains
the full ancient field and original two-anchor initial geometry. This
improves the coefficient and optional-stopping interfaces over a pair of
tag-selected rows.

It does not give a common scalar row. Nor is full curvature on paths
after a branch exit controlled: their probability is small, but their infinite
small-mark curvature cannot be bounded by that probability alone.
The same caution applies to the full un-stopped field energy and source
variation. Only the active curvature, capped supermartingale source and
the displayed optional deficits are paid here. Markov uniqueness and
scalar forward closure remain unproved.

The fixed-s classifier conclusion uses only (CSO4.2), stable moments,
the exact field modulus and the original anchors; it does not borrow
any unproved full-energy estimate. Increasing the soft threshold to
alpha L eta(t)m0 would increase the paid positive source by L. No
improvement in that L dependence is claimed.

Dependencies: MRP and STE at their frozen repository scopes; CER's
continuous-row compactness algebra; OLU's classifier after its receiver
estimate; AHB, `current_ancient_horizon_curvature_budget.md`, blob
`1f03dfed40ed048469ae409ca9921d6bc36be82c`, and its independent
`scalar_audit_ancient_horizon_budget.md`, for the explicit all-horizon
overshoot bound. The cap argument and common-row construction are new.
