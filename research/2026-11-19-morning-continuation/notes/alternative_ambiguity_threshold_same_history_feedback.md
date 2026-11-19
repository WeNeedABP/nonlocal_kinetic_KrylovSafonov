# Ambiguity-threshold feedback on the same native history

Date: 19 November 2026 UTC. Author: `/root/alternative`.
Identifier: **ATF32**, version 1.
Status: exact actual-feedback refinement and remaining debt. The native
age-integrated ambiguity-weighted curvature estimate is not proved.

This uses PFC32 v1.1, blob
`1564ce77441c9849912e893879daee284b4f9298`, and its independent audits
`56ad99749692b77da0625adcb0133a7f349f3af6` and
`b9043efd96323dca9732918b45938915fd1dc313`. The exact original-contact
source algebra is NCR32, blob
`7bcc66dbb9f1842c82728ef53a47f244c3ecb7a1`, audited at
`cce39815ab3d13cb533d3a9de4dbe10c11e5600e`. Those candidates were read
and constructed in this continuation. The new point is to compare a
negative current with curvature weighted by the ACTUAL conditional
live probability. This keeps all current costs on the source-paid
pre-exit history without allowing the row to inspect an individual
particle's stop flag.

## 1. Native law, one current, and the sender loss

Fix all PFC classical-stage, positive-age, padding, phase-cutoff and
finite controlled-annulus parameters. In particular the real physical
phase continues after its honest source exit tau_j, while

    F_t=clip(W_j(t wedge tau_j,Z_(t wedge tau_j)))

is frozen thereafter. All conditional quantities below are from this
same actual augmented law M_t. At dt-almost every time use its
predictable version. Let mu be the physical phase law and put

    fbar(z)=E[F|Z=z],   s(z)=E[F^2|Z=z],
    pi(z)=P(t<tau_j | Z=z),
    d(z,w)=|delta_w^2 W_j(t,z)|.                     (ATF1)

Thus `pi mu=mu_live`. The row may depend on pi as a deterministic
functional of the actual population law; it does not take an individual
live/dead flag or immutable bit as an argument.

For each prescribed observer age h use the exact PFC posterior

    P_h=K_h*mu,   Q_h=K_h*(fbar mu),
    Ptilde_h=P_h+delta R_h,    u_h=Q_h/Ptilde_h,
    G_h=K_h*u_h,              B_h=K_h*(u_h^2).

Here delta is the fixed padding mass and the auxiliary population has
label zero. Its explicit constant-row dynamics remain separate from
the real feedback row. Define the real sender loss

    ell_h(z)=s(z)-2 fbar(z)G_h(z)+B_h(z)
            =E[(F-u_h(z+E_h))^2 | Z=z] >=0.          (ATF2)

The conditional expectation holds F at its sending value and samples
an independent observer noise E_h. For a velocity mark w, let e_w=(0,w).
The exact physical current coefficient is

    c_h(z,w)=delta_w^2 B_h(z)-2 fbar(z)delta_w^2G_h(z).

The two received squared losses, with that SAME sending conditional
law of F held fixed, are nonnegative. Subtracting the two sender losses
therefore gives the pointwise inequality

                       c_h(z,w)>=-2 ell_h(z).         (ATF3)

Choose ONE nonnegative age weight omega and define

    C(z,w)=int omega(h)c_h(z,w)dh,
    ell_omega(z)=int omega(h)ell_h(z)dh.              (ATF4)

No mark or state is allowed to choose its own age. Equations ATF3--4
give `C>=-2 ell_omega` pointwise.

The exact total padded Brier risk is

    R_delta(h)=E F^2-int Q_h^2/Ptilde_h.

A direct calculation, including the zero-label auxiliary population,
gives

    int ell_h dmu
          =R_delta(h)-delta int R_h u_h^2 <=R_delta(h).          (ATF5)

The subtracted term is nonnegative. No auxiliary law is silently
refitted to the real coefficient, and no conditional mean at a live
source is silently identified with the frozen-label mean after exit.

## 2. A source-weighted ambiguity threshold

Let gamma>0 and zeta>0 be fixed parameters. The latter supplies a
strictly positive denominator on the controlled annulus. With
`r(w)=min(|w|^2,1)`, put

    D(z,w)=gamma pi(z)d(z,w)+zeta r(w).               (ATF6)

Use the same smooth increasing theta as PFC: it is zero on (-infinity,0]
and one on [1,infinity). Define

    B(z,w)=theta(2+C(z,w)/D(z,w)),
    A_epsilon(z,w)=theta(-a(z,w)/(epsilon r(w))),
    q=q_lo+Lambda chi_z chi_w A_epsilon B,           (ATF7)

where `a=delta_w^2 min(W_j,1-W_j)`. All mark functions are even. The
full stable q_lo baseline is unchanged, including every inner and
outer mark. The excess has the same fixed finite proposal annulus as
PFC and uses the same common physical state.

Two exact implications are crucial:

    1-B>0  implies C<-D<=-gamma pi d,
    B>0    implies C>-2D.                            (ATF8)

Thus positive sender ambiguity is necessary for any source debit, and
the negative current left in the un-repaired transition band is
weighted by actual live curvature rather than by un-stopped curvature.

## 3. This is still one actual feedback law

PFC's positive finite-proposal renewal construction applies with one
additional conditional scalar pi. To check the only new continuity
step, write mu_live for the corresponding finite submeasure. For two
candidate augmented probability laws M,N, the same common-dominator
calculation as PFC gives

    int |pi_M-pi_N|dmu_M
       <=||mu_live,M-mu_live,N||_TV+||mu_M-mu_N||_TV
       <=2||M-N||_TV.                              (ATF9)

On the controlled compact phase/mark set d is a bounded continuous
fixed-stage function, while `D>=zeta rho^2`. The map in ATF7 is
therefore Lipschitz in C and pi with finite constants depending on the
displayed fixed parameters. PFC's weighted continuity for C and ATF9
make the positive proposal measure `M J_M` Lipschitz in total variation.
The identical short-time renewal contraction, iteration, and actual
last-proposal identification then give a genuine self-consistent law.

No exit-time weak convergence is used: the augmented baseline already
stores the literal exit and label. The coefficients depend on its
unconditional law, not on a particular particle's stored label or flag.
The constants need not remain uniform as zeta, the mark cutoff, or the
observer age floor tends to zero.

## 4. Exact original source and paid physical current

Before the honest exit let

    b(z,w)=s_fold(W_j(z)) delta_w^2 W_j(z),
    g=b-a>=0,

with the same fold convention and original PDE tangent as NCR32.
In particular `b_-<=d`. The original source inequality for ATF7 is
unchanged except for its explicit debt

    D_conf=(Lambda/2) E int_0^T 1_(t<tau_j)
                    int chi_w(1-B)b_- nu(dw)dt.      (ATF10)

The A_epsilon regularization and the unchanged cutoff debts are those
in PFC. Let A_native denote the same full pre-exit integral of A_W.
Its source estimate still has the form

    A_native <=C[e_native+D_conf+E_cut+epsilon T I_r],
    I_r=int r(w)nu(dw)<infinity.                     (ATF11)

Every original receiving gap, full tail, and true exit cost remains in
the stronger NCR/PFC ledger.

For the physical current, the real and auxiliary constant baselines
give the same exact `q_lo D_(0,delta,h)` term as PFC. The real excess
current, integrated against the declared age weight, is

       (Lambda/2) int chi_z chi_w A_epsilon B C dmu nu.

By ATF8 it is at least `-Lambda int chi_z chi_w D dmu nu`. Crucially,
`pi mu=mu_live`, so after physical-time integration,

    int omega(h)J_delta(h)dh dt
      >=q_lo int omega(h)D_(0,delta,h)dh dt
                      -Lambda gamma A_native-Lambda zeta T I_r.
                                                               (ATF12)

The curvature term is exactly source paid. If d had been used in ATF6
without pi, ATF12 would instead contain the curvature of the continuing
post-exit phase population, which the native source does not pay.
That invalid substitution is specifically avoided here. There is no
additional factor W_omega in ATF12 because C is one aggregate current.

For a transport-paid observer, its exact physical birth baseline is
subtracted from q_lo as in PFC. The own-copy dissipation, the same birth
row, the physical boundaries, and the native martingale/source terms
are retained. The latter still have the already proved estimate with
their honest factor W_omega. ATF12 is not a new boundary cancellation.

## 5. The remaining debt is an ambiguity-weighted small-curvature part

Use ATF8 and ATF3 on the repair set. Whenever `pi b_->0` contributes to
ATF10,

               0<pi d<2 ell_omega/gamma.             (ATF13)

Writing the source integral under the full physical mu, this proves

    D_conf <=(Lambda/2) int dt dmu(z) int chi_w
       pi b_- 1_{0<pi d<2 ell_omega/gamma} nu(dw)
      <=(Lambda/2) int dt dmu(z) int chi_w
                 min(pi b_-,2 ell_omega/gamma)nu(dw). (ATF14)

This is a genuine same-history bound. In particular, if the observer
has zero sender squared loss, C is nonnegative for every mark, so this
debt vanishes. Generic fine-scale coefficient oscillation alone does
not produce a negative conflict at such a perfectly decoded sender.

ATF14 does not reduce to the integral of ell_omega times the infinite
mark measure. That reduction would be false. It keeps either the
original mark curvature or its exact sublevel restriction.

There are two useful precise dominations. First, on any fixed positive
observer-age interval, boundedness of u_h and convolution give

    |c_h(z,w)|<=3||delta_w^2 K_h||_1,
    |C(z,w)|<=K_omega min(|w|^2,1),
    K_omega=3 int omega(h)||D_v^2K_h||_1dh+12 W_omega. (ATF15)

Thus on the repair set

            pi b_- <=K_omega r(w)/gamma.             (ATF16)

This is a mark-integrable bound independent of the classical j at
fixed observer parameters. Its deterioration at a native fine age is
explicit; it is not replaced by a uniform heat-kernel assertion.

Second, at a FIXED classical stage, choose a finite M_j with
`d(z,w)<=M_j r(w)` globally. Put theta_sigma=1-sigma/2. The elementary
stable radial integral yields, for all A,L>=0,

    int min(A r(w),L)nu(dw)
                    <=C_(d,sigma) A^(sigma/2)L^theta_sigma.

Apply it to A=pi M_j and L=2ell_omega/gamma, then use Holder with
`sigma/2+theta_sigma=1`, ATF5, and time integration. One obtains

    D_conf <=C M_j^(sigma/2) gamma^(-theta_sigma) T^(sigma/2)
       [int_0^T int omega(h)R_delta(t,h)dh dt]^theta_sigma.
                                                               (ATF17)

This is an actual fixed-stage estimate, not a native uniform one.
M_j can diverge, the padded risk can include stopped-label ambiguity,
and the coarse/birth ambiguity need not be small. PFC's required-order
fine-face qualification remains in force.

## 6. Exact unresolved payment

The next estimate must pay ATF10 or ATF14 under the SAME law using the
native source and a declared own-amplitude/history square. Generic
selector Dini costs, arbitrary old-law curvature integrals, and a
different age for every mark do not supply it. The finite positive-age
domination ATF16 is useful for limits at fixed observer parameters but
does not itself force the debt to zero.

For example, splitting marks at rho and using only a sender-height
bound produces a sublinear modulus of the form
`constant * height^(1-sigma/2)`. A differential inequality with that
modulus admits nonzero growth from a zero limiting entrance and hence
does not close the native bootstrap. An own-amplitude or source-specific
improvement is still necessary.

Likewise, the birth-row-subtracted risk used in a communication
rectangle cannot replace ell_omega in ATF3: that difference need not
be a pointwise nonnegative sender loss. The initial ambiguity and all
rectangle faces must remain explicit until an actual history identity
pays them. This note isolates that obligation rather than claiming it
has been removed.
