# Put the range barrier inside a one-sided wide-row selector

Date: 2026-11-18 UTC. Author: `/root`.
Identifier: **SBR28**, version 1.
Status: complete proposed auxiliary construction; independent audit requested.
The unrestricted target and the full observed-current inequality remain open.
This declares a NEW actual law. Its lower and upper bounds may depend on the
fixed failure parameter alpha, while its initial native error does not.

## 1. Original comparison and auxiliary parameters are different

Keep the fixed-alpha classical fields W_j from CPB/BSH on a fixed strip
[0,H]. On the classical PDE box there is an original comparison row k_j
such that

    T W_j+L_(k_j)W_j=e_j, |e_j|<=h_j ->0,
    lambda<=k_j(z,w)<=Lambda,
    L_k f=(1/2)int delta_w^2 f k nu(dw),
    nu(dw)=|w|^(-d-sigma)dw.                              (SBR1)

The comparison row need not itself be realized by a stochastic law. Use
the inherited classical Pucci/source recovery if necessary. Its bounds
are the ORIGINAL fixed lambda,Lambda throughout this construction.

For each fixed alpha choose arbitrary finite numbers

    0<q_lo<lambda,       q_hi>Lambda.                       (SBR2)

They are fixed before j tends to infinity. They may subsequently tend to
zero and infinity, respectively, as alpha decreases. No uniform-in-alpha
upper-row moment estimate is asserted. Let eps_j>0 satisfy

    (q_hi+Lambda+1)eps_j ->0 at fixed alpha.                 (SBR3)

These auxiliary rates are not being inserted into the hypotheses or
allowed constants of the authoritative target.

## 2. A deterministic barrier paid only under original rows

Use DFB28's smooth ancient range barrier B_alpha, whose COMPLETE absolute
stable second-difference and transport bounds are C_H alpha. Enlarge its
fixed multiplier if necessary. Let eta_j be the classical approximation
error, M_j>=1 its global bound, and use BSH's kinetic radius and cutoff:

    R=R_j^(1/(1+sigma)),
    U_j={|v|<R, |x|<R^(1+sigma)},
    C_j=4M_j[theta(v/R)+theta(x/R^(1+sigma))],

where theta is zero on the half unit ball and one outside the unit ball.
Define

    B0_j=2B_alpha+2eta_j+C_j,
    B_j(t,z)=B0_j(z)+D_j(H-t),                             (SBR4)

with D_j chosen so that, for EVERY even row k in [lambda,Lambda],

    (T+L_k)B_j<=-h_j-sel_j on U_j,
    sel_j=C_psi(q_hi-q_lo)eps_j int min(|w|^2,1)nu(dw)/2.   (SBR5)

Such a choice has

    D_j=C_H alpha+C_cut M_j R^(-sigma)+h_j+sel_j.            (SBR6)

Both constants C_H and C_cut depend on the ORIGINAL upper bound Lambda,
not q_hi. Indeed the cutoff transport is O(M_j R^(-sigma)), and the
full original-row velocity generator has that same bound. DFB supplies
the corresponding C_H alpha bound for 2B_alpha. The decreasing-time
term has derivative -D_j and no velocity increment.

The global deterministic range and true receiving bounds are

    B_j>=dist(W_j,[0,1])+alpha,
    B_j>=2M_j at every true U_j receiver.                   (SBR7)

Inside the approximation box the first assertion follows from B_alpha
and eta_j; outside it a cutoff equals one and covers the bounded W_j.
The larger coefficient 4M_j is harmless and permits strengthened range
domination. On the fixed compact initial sources,

    B_j(0)<=C_H alpha+o_j(1),                              (SBR8)

with C_H independent of q_lo,q_hi. The selector contribution in this
formula vanishes by SBR3, at the mandated fixed-alpha j limit.

No estimate of the future expectation of B_j under a q_hi-row is used.
In particular SBR5 is NOT a claim that B_j is a supermartingale under
the auxiliary row constructed next.

## 3. A continuous common selector for the two shifted fields

Set

    g0=W_j+B_j,       g1=1-W_j+B_j,
    a_i=(delta-g_i)_+,       0<delta<1/4.                  (SBR9)

Then g_i>=0, g0+g1=1+2B_j>=1, and

    0<=a_i<=delta, a0 a1=0, a0+a1<=delta.                  (SBR10)

Choose a smooth chi with 0<=chi<=1, chi=1 on (-infinity,delta], and
chi=0 on [1/3,infinity). The two sender masks chi(g0),chi(g1) have
disjoint supports. Let

    psi_+(r)=0 for r<=0,   psi_+(r)=1-exp(-r^2) for r>0.

This is continuous (indeed C^1), lies in [0,1], and satisfies
`sup_(r>=0) r(1-psi_+(r))=C_psi<infinity`. With
`r0(w)=min(|w|^2,1)`, declare the ACTUAL row

    q_j(z,w)=q_lo+(q_hi-q_lo) sum_(i=0,1)
       chi(g_i(z)) psi_+(-delta_w^2 g_i(z)/(eps_j r0(w))).  (SBR11)

It is continuous at every nonzero mark, even in w, and lies in
[q_lo,q_hi]. At an active hinge a_i>0 its own mask equals one and
the other is zero. If `delta_w^2 g_i=0`, this selector chooses q_lo
exactly, not the midpoint of the auxiliary interval.

For fixed alpha,j, construct one actual full-tail law by the same
positive q_lo-stable baseline and finite-annulus interlacing used in
GEC/OHR, followed by tightness and continuous-generator passage. All
required bounds are finite because q_hi is finite at fixed alpha.
Start from the unchanged compact distribution with its original bit I.
No law or occupation estimate from a different selector is imported.

At the kinetic boundary the masks vanish because B_j dominates M_j;
the row can be extended there and outside by q_lo. Stop at the first
actual U_j exit, retaining its true phase, including any velocity
overshoot or continuous spatial exit. Both a_i receivers are zero by
SBR7. Continue each stopped feature as that literal zero.

## 4. Exact drift inequality with separate curvature signs

At an active sender put D_i=delta_w^2 g_i and let R_i(w)>=0 be the
paired convex remainder of r ->(delta-r)_+. Then

    delta_w^2 a_i=-D_i+R_i(w).                             (SBR12)

For either i, SBR1 and SBR5 imply

    (T+L_(k_j))g_i <=-sel_j.                              (SBR13)

The source has opposite sign for g0 and g1, but its absolute bound h_j
was paid in both cases. The exact product/convex formula gives

    b_q a_i >=sel_j+(1/2)int[(k_j-q_j)D_i+q_j R_i]nu.      (SBR14)

If D_i>=0, q_j=q_lo and
`(k_j-q_j)D_i >=(lambda-q_lo)(D_i)_+`. If D_i<0, SBR11 gives

    (k_j-q_j)D_i
       >=(q_hi-Lambda)(D_i)_-
                            -C_psi(q_hi-q_lo)eps_j r0(w).

The integrated last term is precisely paid by sel_j. Therefore

    b_q a_i >=(1/2)int[
       (lambda-q_lo)(D_i)_+
       +(q_hi-Lambda)(D_i)_-
       +q_j R_i]nu >=0.                                  (SBR15)

Every physical mark is retained. At an inactive sender a_i=0 the
receiving contribution is nonnegative. At the hinge level the same
convex approximation/Tanaka convention as BSH retains the nonnegative
corner contribution. Thus both stopped coordinates are bounded
submartingales on this newly declared law.

For a_i>=delta/2, a useful stronger comparison follows. If R_i=0,
`|delta^2 a_i|=|D_i|`. If R_i>0, one untruncated receiver is below
zero while the other positive receiver is at most delta, hence
`delta^2 a_i<=delta-2a_i<=0`; SBR12 then gives
`|delta^2 a_i|<=|D_i|`. Consequently on these senders,

    b_q a_i >=min(lambda-q_lo,q_hi-Lambda)/2
                                      int|delta^2 a_i|nu. (SBR16)

This near-cap coefficient need not degenerate when q_lo decreases.
Globally the immediate curvature coefficient from SBR15 is only
`min(lambda-q_lo,q_hi-Lambda,q_lo)/2`. In particular, positive
curvature of a small hinge produced by R_i alone is not automatically
charged at the high rate. This is a real retained low-source branch.

## 5. Initial error, full reservoir and future fidelity

The same initial anchors and SBR8 give

    E|a_i(0)-delta 1_(I=i)|<=C_H alpha+o_j(1),             (SBR17)

with the leading constant independent of the two auxiliary rates.
Bounded submartingality and SBR10 now prove, directly on this law,

    sup_(t<=H) E|a_i(t)/delta-1_(I=i)|
                                  <=C_H alpha/delta+o_j(1),
    J=delta^2-a0^2-a1^2>=0,
    E J(t)+E int_0^t [Gamma_q(a0)+Gamma_q(a1)]ds
                                  <=E J(0)<=C_H alpha delta+o_j(1),
    E[K0(H)+K1(H)]<=C_H alpha+o_j(1).                    (SBR18)

Here K_i is the actual nonnegative drift compensator, all stopped
features and brackets include the true exit, and any favorable
corner term is retained. Conditional on I=i, the expected correct
coordinate cannot decrease, while the opposite coordinate is at
most delta minus the correct one. This proves the first line without
a future barrier moment or old-law fidelity assertion.

For each fixed alpha the upper-row moment and cutoff removal constants
may depend on q_hi. Their j errors still vanish before alpha decreases.
The bounded-feature coarse and fine Gaussian faces use SBR17, global
cap/disjointness, and the support implications

    a0>0 => W_j<delta,    a1>0 => W_j>1-delta.

Thus they do not acquire an unproved alpha-uniform q_hi moment premise.
The exact bracket and positive drift budgets in SBR18 are uniform in
the auxiliary rates after that fixed-alpha limit. Absolute transport,
raw-field work, and the old smooth-fold/flip ledger are not asserted
to have the same uniform bounds.

## 6. What this changes, and what it does not

The earlier procedure first selected a row from raw W and then made
B a supermartingale under that row. That pays the barrier using its
auxiliary upper bound. SBR selects from the SHIFTED g_i and compares
with the original k_j before choosing the law. The large L_q B term
is consequently already inside SBR14, rather than an extra error.

This permits genuine experiments with q_lo tending to zero and q_hi
increasing with alpha while keeping the original initial O(alpha)
deficit and the exact bounded reservoir. It does not prove that the
full Gaussian current improves. Zero paired curvature uses q_lo, but
ZLC's full-mark A=0,D>0 configuration leaves an original-row tangent
debit independent of q_lo. Its large positive native drift may give
a short-duration mechanism; a signed, entropy-weighted integrated
estimate is still required. No such estimate is claimed here.

Sources inspected: BSH28 v1 `7f2970c0ef95bd764a1ccb81b0e7c92ca98228b3`;
DFB28 v2 `9c1127952e835436345db351fdbb8f8df5760c76`;
CPB v2 `9c264371414cff9e6206dfe9c9abb6c36147c00d`.
The new shifted-field selection and its uniform initial-error scope
are derived here; the independent algebra checks by product_current
and material_time preceded the requested frozen-byte audit.

Fixed active research deadline: 2026-11-18 04:39:15 UTC.
