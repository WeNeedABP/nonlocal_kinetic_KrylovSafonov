# Retained lower subclock: physical balance and the exact Doob response

Date: 2026-11-01. Author: `/root/lower_activity`.
Status: exact finite-clock interface, and its fixed-positive-observation
infinite-clock extension in the independent-physical-prior case. The
terminal-Doob response is isolated without assuming time differentiability.
No strict entropy contraction or zero-blur transfer is asserted.

Inputs: RSG `lower_activity_retained_subclock_source_gauge.md`; PWT
`stable_diagnostic_physical_weight_two_time.md`; GHC
`stable_diagnostic_gaussian_heat_cancellation.md`; MHI and TTH.

## RCI1. The source proof and the balance can use the same label

Start with RSG's unchanged actual unmarked law. Its disjoint fresh
categories are a finite A birth channel and a deterministic outer B
channel, leaving a fixed lower stable floor in K-j. Suppose the B
channel has variance/direction labels (q,theta) with time-homogeneous
intensity da nu(dtheta,dq), q<=Q, and integral q nu<infinity. The common
auxiliary observation assigns covariance

    Sigma=tau sum_(s<r<=t)q L_(r-s,theta)L_(r-s,theta)^T,
    L_(a,theta)=(-a theta,theta),

as well as positive spatial base covariance and the fixed rational
current-velocity kernel p_R. This is an auxiliary observation; its
Gaussianity must not be confused with that of the actual remaining
endpoint. If the physical B marks are truncated, the state operator
retains their actual mark law; only the auxiliary observation above
is Gaussian.

RSG first proves its source estimate with the stronger full marked
outer clock (r,q,theta,w), then coarsens by conditional Jensen. Thus
its labeled negative-source-log estimate is valid when only the future
(r,q,theta) clock is retained in PWT. No complementary non-A clock is
being silently substituted. Past/source labels may be retained whenever
they are measurable before s; future B increments are independent of
this past because the selected channel has deterministic characteristics.

In particular the physical weighted law at s is independent of the
future B configuration, after any such past disintegration. Conditioning
on the FULL future B marks also preserves this independence for physical
weights; it is not needed for the Gaussian covariance calculation.
RSG's infinite-clock extension preserves the remaining actual
compensator. The physical, not independently translated, state operator
is the one used below.

## RCI2. Exact physical-weight balance and no double counting

Let H be the regularized perspective entropy

    H(m,n)=integral m[(1+r)log(1+r)-r], r=n/m.

Let F(s,t) be its expectation over the future retained clock, with
physical weights G_s and Z_h(s). The finite-clock PWT identity is
unchanged by replacing its earlier clock convention by this retained
subclock:

    partial_s F=P_R+C_state+L_v+B_source/h-D_death/h+O_source,
    partial_t F=-L_tilt.                              (RCI1)

Here C_state includes the actual retained-B state jump operator and
all unobserved remaining state jumps. A-source weight increments are
B_source and O_source; they are not counted again in C_state. The
remaining characteristics stay actual under the label. Rational
moderation pays their collision contribution under the inherited
upper-tail/moment reduction, exactly as in RCC. The receiving-source
negative logarithm is now paid under this same retained-clock convention
by RSG, including its two-channel slow gauge when the stated category
budget leaves room.

Write j_R and j_G for relative rational and Gaussian noise fluxes, and
j_total=j_R+j_G. The actual physical velocity flux relative to the
observed ratio is -j_total. Define

    P_phys=-integral j_total.grad_x log(1+r),
    I_ab=integral m(partial_a r)(partial_b r)/(1+r).

Gaussian integration by parts gives

    j_G=-m[Sigma_vx grad_x r+Sigma_vv grad_v r],
    P_R-P_phys=tau sum q[a I_(x theta,x theta)-I_(x theta,v theta)].
                                                               (RCI2)

In particular Sigma_vx is NEGATIVE for L_a=(-a theta,theta). The
spatial-square term in RCI2 has a positive sign. It is not favorable
dissipation.

GHC independently derives, and a direct reconstruction verifies,

    E(P_R-P_phys)=L_tilt-L_v.                         (RCI3)

For clarity, the one-atom heat loss H_a=H(M)-H(G_(tau q L_aL_a^T)M)
has derivative tau q[a I_xx-I_xv] at the atom-smoothed pair, with
REST prior M fixed. Mecke followed by integration over a in [0,t-s]
gives exactly H_(t-s)-H_0. Both endpoint losses are already present
in RCI1. Hence, along a fixed lag l,

    E P_phys=d_s F(s,s+l)-C_state+D_death/h
                                      -B_source/h-O_source.      (RCI4)

This is an identity, not a lower-ellipticity improvement. Counting
RCI2's quadratic or a fraction of its atom heat loss as an additional
negative term after RCI3 would count the same Gaussian effect twice.
In particular q I(G_q M)<=2[H(M)-H(G_q M)] can pay a positive
quadratic estimate, but cannot produce a second dissipation from it.

At a fixed positive spatial blur and fixed finite ratio cap, rational
velocity scores and Gaussian spatial scores bound the integrand in
RCI2 by C q(1+a), uniformly over the rest clock. Thus the signed
Campbell integral is absolutely integrable when integral q nu<infinity;
finite-band exhaustion justifies RCI3 for the infinite bounded-q clock.
The constant can diverge when the spatial base blur vanishes. No
uniform zero-blur limit is obtained by this passage.

LTC, when its actual exponential old-velocity moments and recent second
moments are available, bounds integral |j_total|^2/n by
C[1+log^2(1/h)] after this common observation, including the clock label.
This concerns the ORIGINAL physical velocity posterior means. It is
not a bound on j_R alone. Combining it with RCI4 still introduces a
spatial score unless an additional signed same-law estimate is supplied.

## RCI3. Terminal Doob priors: the exact extra response

The independent-prior premise is false for general terminal Doob
weights. At fixed s<t and rest future clock omega, write U^0 for the
current-state weighted pair when one extra B atom is absent. For an
atom (a,theta,q), 0<a<l=t-s, write U^a for the ACTUAL current-state
pair with that atom present, before its auxiliary Gaussian covariance
is added. All remaining covariance and p_R are denoted by O_omega.
Set

    F_a(U)=H(G_(tau q L_aL_a^T) O_omega U).

The old Doob weight in the counting construction is
2-exp(-lambda_A l/2)W_s and is independent of the extra B atom.
The recent weight is exp(-l/h)Z_h(s)+R_a, where

    0<=R_a<=K_l,  K_l<=C(1-exp(-l/h)).

Consequently U^a-U^0=(0,e_a), with |e_a|<=K_l rho_s. This pointwise
bound does NOT imply a modulus of continuity or bounded variation of
a -> e_a; the accepted-source field and the actual later row are only
measurable. The state law and every future response remain actual.

The Gaussian part of the Mecke integrand is

    -partial_a^obs F_a(U^a),                         (RCI5)

where partial^obs differentiates ONLY the covariance direction,
holding U^a fixed. Replacing this by the full derivative of
F_a(U^a) discards the response of the actual terminal-weight prior.
If, under additional assumptions, U^a is differentiable as a measure
and every term is integrable, define

    R_a=DH(G_a O_omega U^a)[G_a O_omega partial_a U^a].

Then the exact identity is

    integral_0^l -partial_a^obs F_a(U^a) da
        =F_0(U^0_extra)-F_l(U^l_extra)+integral_0^l R_a da. (RCI6)

The endpoint notation means the actual Palm prior with an extra atom
at that endpoint, not the no-extra-atom prior U^0. At the TERMINAL
endpoint, a non-A atom changes no terminal counting/recent weight;
causality therefore gives U^l_extra=U^0. At the CURRENT endpoint the
future-birth response generally survives, U^0_extra=U^0+(0,e_0).
Thus the independent-prior heat difference acquires both an incoming
endpoint response and the integral of the interior prior response.
Neither can be dropped based only on the bound |e_a|<=K_l rho_s.

## RCI4. A finite-shift formula that needs no response derivative

There is a rigorous version before any atom-time differentiation.
For any partition 0=a_0<...<a_N=l and actual priors U_i=U^(a_i),

    sum_i [F_(a_i)(U_i)-F_(a_(i+1))(U_i)]
      =F_0(U_0)-F_l(U_N)
         +sum_i [F_(a_(i+1))(U_(i+1))-F_(a_(i+1))(U_i)]. (RCI7)

This is a telescoping identity. The left side changes only the
observation direction; the last sum changes only the actual Doob
prior at a fixed observation. It retains the same law and clock
labels at every step. If the relevant limits exist, it gives RCI6.
Without time regularity, the final sum is the exact response remainder;
it is not legitimate to replace it by zero or by an unspecified
integrable derivative.

At fixed h the ratio cap and the bounded positive future remainder
give the uniform entropy perturbation bound

    |F_a(U^a)-F_a(U_base)|
              <=C K_l mass(rho_s) log(1+C/h+C K_l),    (RCI8)

where U_base has the same old component and recent component
exp(-l/h)Z_h(s), so U^a-U_base is nonnegative. To prove RCI8, integrate
psi'(r)=log(1+r) along the numerator segment and use the ratio cap.
This controls each endpoint entropy perturbation. It does not control
the total variation of the last sum in RCI7: an arbitrary sequence of
bounded measurable source responses can oscillate between its endpoint
bounds as the partition is refined. The observation changes between
successive summands, so these response increments do not telescope
by themselves.

MHI pays a one-sided CURRENT-velocity Bregman response using rational
scores. It does not bound the interior tilted response in RCI7, whose
spatial direction is a theta. RSG pays a receiving-source logarithm;
it does not estimate atom-time derivatives of future source values.
FLG/FGR can bound positive remainder entropy or heat loss after a
common observation, but they do not give the required signed total
response for arbitrary measurable a -> U^a.

Thus the retained-clock construction now has a paid source-log premise
and an exact physical-weight Gaussian cancellation. Its remaining
strict diagonal gate is unchanged. The terminal-Doob alternative has
the additional explicit RCI7 response obligation. A proof must either
estimate this signed response from actual chronological dynamics, or
stay with physical weights and pay their unblurred spatial current.

## RCI5. RFS pays the observation response; the surviving Palm Bregman term

Subsequent RFS (`lower_activity_bounded_remainder_fisher_stability.md`)
strengthens the conclusions of RCI3--4. Its same-pair Fisher-mixture
estimate and reverse Gaussian Fisher bound pay the full Mecke-integrated
observation-only atom-time response by C K_l/l, without a modulus of
continuity of the actual future-birth prior. For the scale-truncated
clock qmax=Q0 l^(2/sigma), this is C/h; the fixed-cutoff version has
that bound for sigma>1 and the recorded threshold losses otherwise.
It also pays common-heat loss perturbations in both the current and
terminal directions. Thus RFS16 gives the approximate terminal-Doob
Gaussian cancellation

    E(P_R^D-P_phys^D)=L_tilt^D-L_v^D+O(1/h).          (RCI9)

The O(1/h) statement includes averaging the actual bounded old mass
and normalized recent mass. It is uniform in the spatial base blur.
A changing-lag cutoff is not differentiated silently: choose its value
at the lag under consideration, or include its explicit boundary term.

There is a precise algebraic reason why RCI9 still does not close the
Doob balance. At a current atom put

    M_q^- =G_q(M0+e_q),  Ubar_q=M0+e_q,

where only the recent component changes, and e_q is the difference
of two bounded positive future-birth remainders. The exact TTH response
term simplifies to

    E_resp(q)
      =DH(M0)[e_q]-[H(G_q Ubar_q)-H(G_q M0)]
      =-B_H(Ubar_q||M0)
                       +L_q(Ubar_q)-L_q(M0).        (RCI10)

Expanding the definition of B_H verifies both equalities, including
the minus sign. This equality is valid at fixed finite clock and
positive observation/entropy regularization; infinite sums require
the stated integrability of the combined terms.

The heat-loss perturbation in RCI10 is now paid (already by the
current-v rational scores, or by RFS14). The surviving quantity is

    B_Palm=E integral B_H(Ubar_q||M0) nu(dq)>=0.       (RCI11)

For psi and a common old density, it is precisely

    integral m0 D_psi(r0+e_q/m0,r0).

Because psi''<=1, each individual term is at most
(1/2) integral e_q^2/m0<=C K_l^2 mass(rho_s). But the retained clock
has infinite small-q activity, so this bound alone does NOT prove
integrability of RCI11. Unlike a common heat-loss difference, RCI11
has no demonstrated small-q factor. It is an actual add-atom prior
response, not an arbitrary frozen-prior Bregman term.

Combining TTH's signed fixed-lag balance with RCI9--10 therefore leaves,
up to the paid O(1/h) errors,

    P_phys^D=d_s F_D-A_state-J_state-T_weight+B_Palm. (RCI12)

The state and terminal source terms are exactly those in TTH; no
incoming source has been changed into a receiving source away from
the diagonal. In particular B_Palm has a PLUS sign when solving for
an upper physical-current bound. It cannot be discarded as favorable
in that use of the identity.

The ordinary bounded-supermartingale energy of future births controls
actual endpoint-posterior jumps with a fixed retained clock, as in FPB.
It does not automatically control RCI11, which compares the incoming
prior under two DIFFERENT future clock configurations (one extra atom
versus no extra atom). Establishing that comparison requires an actual
label-response estimate. No inverse Poisson Poincare inequality is
available merely because the future-birth value is bounded.

Finally ODG's strict common-heat Bregman gain at a CURRENT atom concerns
the vertical direction aligned with p_R, whose total heat/current budget
is already O(integral q nu). The expensive terminal direction is tilted,
and its addition contributes a heat loss rather than a new deletion
Bregman term. RCI9 repays the Gaussian rotation in the actual Doob
family; it does not create a second negative entropy term. The remaining
concrete obligations are RCI11 together with the actual state/current
and off-diagonal source terms in RCI12, or a direct strict estimate for
the physical-weight unblurred current in RCI4.
