# A finite-source completion gives a normal current in its own convex chart

Date: 2026-11-03. Author: `/root/entropy_gate`.
Status: complete auxiliary derivation; independent audit requested.
Motivation: CBL's bounded cemetery continuation and explicit momentum
correction. The construction below allows a NONCONSERVATIVE positive
weighted population, by adding both forward and backward auxiliary
cemetery lines. No path decomposition or changed original process is
needed. It does not identify this new chart with the old PPA/TEC chart.

## FSC1. Abstract physical data

Work in one position coordinate, on a fixed interval [0,T]. Let
nu_t(dx,dv) be a nonnegative finite phase measure, with ordinary time
measure dt nu_t, supported in |x|<=Q and |v|<=R. Write

    rho_t(dx)=integral nu_t(dx,dv),
    j_t(dx)=integral v nu_t(dx,dv),
    P_t(dx)=integral v^2 nu_t(dx,dv).

Suppose the TWO distributional sources

    partial_t rho+partial_x j=q,
    partial_t j+partial_x P=b                         (FSC1)

are finite signed measures on (0,T)xR. Retain the actual finite
endpoint traces. Let m_0=rho_0(R), and put Q_0=|q|((0,T)xR).
The mass function has the BV representative

    m(t)=m_0+q((0,t]xR),      0<=m(t)<=m_0+Q_0.       (FSC2)

Weak right/left traces of rho can be obtained by testing FSC1 against
a countable dense family of compact Lipschitz spatial functions:
each such scalar pairing has a finite measure derivative. Choose
the right version at source atoms; the endpoint traces are then
the corresponding one-sided values. All ordinary dt statements are
unaffected by this convention.

Assume a finite physical normal current on each compact threshold
strip has horizontal part

    H_nu(t,x,a)=(rho_nu^(<a),j_nu^(<a)),
    rho_nu^(<a)=integral 1_(v<a)nu_t(dx,dv)dt,
    j_nu^(<a)=integral v1_(v<a)nu_t(dx,dv)dt.          (FSC3)

Denote its vertical component by Z_nu and its actual finite signed
boundary by D_nu. Both are part of the given physical current, not
constructed from an arbitrary Borel color after taking a limit.

Finally assume the positive synchronized pair-pressure estimate

    sup_(0<e<=1) integral_0^T integral
       g_(sqrt(2)e)(x-y)(v-w)^2
                 nu_t(dx,dv)nu_t(dy,dw)dt <= P_0<infinity. (FSC4)

Here g_e is the scalar Gaussian density of width e. The conclusion
is a uniformly finite normal lift of the ENTIRE physical current
in a convex chart built from nu and its actual sources. Constants
depend on T,Q,R,m_0,Q_0,|b|,P_0 and the stated physical current and
boundary bounds. There is no claim uniform in parameters for which
these data diverge.

## FSC2. Explicit forward and backward cemetery completion

Fix a cemetery velocity M>R, for example M=3R+1. Split q=q^+-q^-
by its Jordan decomposition in spacetime. Define positive measures

    C_t^- = integral_(0<s<=t) delta_(y+M(t-s)) q^-(ds,dy),
    C_t^+ = integral_(t<s<T)  delta_(y+M(t-s)) q^+(ds,dy),
    C_t=C_t^-+C_t^+.

The positive source q^+ is supplied by a cemetery line BEFORE its
source time, and the removal q^- continues on a cemetery line AFTER
its removal time. These are explicit auxiliary measures. They are
not selected original particles or claims about a physical process
running backward.

Direct testing along each affine line gives

    partial_t C+M partial_x C=-q.                   (FSC5)

At an interior time atom of q, C has jump q^-_t-q^+_t=-q_t at
the SAME spatial source point, as required. Set

    nu_t^tot=nu_t+C_t delta_M,
    rho^tot=rho+C,
    j^tot=j+MC,
    P^tot=P+M^2C.

It follows exactly that

    partial_t rho^tot+partial_x j^tot=0,
    partial_t j^tot+partial_x P^tot=b-Mq=:b^tot.    (FSC6)

The total mass is constant and equals

    M_0=m_0+q^+((0,T)xR)<=m_0+Q_0.

All total positions lie in |x|<=Q+MT, and all total velocities
lie in [-R,M]. The auxiliary completion introduces no unbounded
exit velocity or first-moment assumption. Its only momentum source
is the displayed finite b-Mq; no endpoint velocity was invented.

## FSC3. A genuinely convex potential with a paid correction

Let beta be the time projection of |b|+M|q|, so that beta dominates
the time projection of |b^tot|. Define

    H(t,x)=integral (x-y)_+ rho_t^tot(dy),
    C_beta(t)=integral_(0<s<=t)(t-s)beta(ds),
    F(t,x)=H(t,x)+C_beta(t).

The conservation and momentum identities give distributionally

    H_xx=rho^tot,       H_tx=-j^tot,
    H_tt=P^tot-B^tot,
    B^tot(dt,x)=b^tot(dt,(-infinity,x]).

Disintegrate b^tot with respect to beta in time. Its spatial
total variation is at most one beta-almost everywhere, so its
cumulative B^tot has absolute value at most one in those units.
Thus

    D^2F = [[P^tot,-j^tot],[-j^tot,rho^tot]]
                       +[[E,0],[0,0]],
    E=beta(dt)dx-B^tot(dt,x)dx,
                         0<=E<=2beta(dt)dx.        (FSC7)

The first matrix is the moment matrix of (v,-1) under the positive
total law. Both displayed matrix measures are positive semidefinite.
Consequently F is convex. Its local gradient is bounded by constants
depending on M M_0 and beta's total mass. The hinge is finite because
the completed positions have fixed compact support. Use a finite
extension or work first on buffered interior time intervals; the
physical initial/terminal current faces remain those in FSC1--3.

This correction is essential: a time-varying weighted mass alone
would put a time derivative of its mass source into its raw hinge
Hessian. The completion cancels that mass source BEFORE forming
the convex potential, leaving only the finite momentum source.

## FSC4. Active-active mass has no asymmetric extra tag

Convolve F, the ENTIRE physical current and its boundary in x by
the SAME Gaussian g_e. Let nu_e(t,x,dv) be the resulting phase
density in x. The active part of the moment Hessian acting on its
own horizontal threshold current is exactly

    [[P_e,-j_e],[-j_e,rho_e]] H_(nu,e)
       =integral 1_(v<a)(v-w)(-w,1)
                                      nu_e(dv)nu_e(dw).

Put W=v-w, vbar=(v+w)/2, I_a=1_(v<a), I'_a=1_(w<a).
Symmetrization gives

    (1/2) integral W(I_a-I'_a)(-vbar,1) nu_e nu'_e
     +(1/4) integral W^2(I_a+I'_a)(1,0) nu_e nu'_e. (FSC8)

For |a|<=L, the threshold integral of |I_a-I'_a| is at most |W|,
and that of I_a+I'_a is at most 4L. Since |v|,|w|<=R,

    integral_(|a|<=L) |active Hessian term| da
                  <=C_(R,L) integral W^2 nu_e nu'_e. (FSC9)

Integrating in x converts the right side to the genuine pair
integral in FSC4. Its spacetime mass is bounded by C_(R,L)P_0.
The extra tag-difference term from EMD does not occur, because the
positive weighted measure nu is used in BOTH factors. This does
not assert cancellation of EMD's term in the OLD unweighted chart.

## FSC5. The active-cemetery interaction is paid by a moving CDF

There is a direct bound requiring no particle or current-curve
superposition. Fix ANY complete affine line

    ell(t)=y+M(t-s)

and any nonnegative spatial probability density g with bounded
smooth cumulative G. Test FSC1 with G(x-ell(t)). Since M>R,
the flux below is nonnegative, and the exact weak balance gives

    integral_0^T integral g(x-ell(t))[M rho_t(dx)-j_t(dx)]dt
       = integral G(x-ell(0))rho_0(dx)
           -integral G(x-ell(T))rho_T(dx)
           +integral G(x-ell(t))q(dt,dx)
       <=m_0+Q_0.                                 (FSC10)

Bounded CDF tests are legal after a compact cutoff equal to one
on the common physical support. Endpoint values use the retained
one-sided traces. In particular this estimate is uniform in the
line's source time s and source point y, even when q has time atoms.

The actual C_t uses only one side of each source time. Dominate it
by the nonnegative measure of COMPLETE lines from |q|, and use the
nonnegative flux in FSC10. Spatial Gaussian convolution in the two
factors gives g_(sqrt(2)e). Tonelli therefore proves

    integral_0^T integral C_e(t,x)[M rho_e(t,x)-j_e(t,x)]dxdt
                         <=Q_0(m_0+Q_0).          (FSC11)

The cemetery part of the Hessian acting on the ACTIVE horizontal
current is

    C_e integral 1_(v<a)(v-M)(-M,1)nu_e(dv).

After integrating |a|<=L, its norm is at most
2L(1+M) times the left side of FSC11, up to a fixed Euclidean-norm
constant. This gives a uniform finite mixed mass. There is no
cemetery-cemetery term, since the current being lifted is the
given ACTIVE current, not a new total threshold current.

The backward fill in FSC2 therefore creates no unpaid future
compensator. It is used only as a positive deterministic measure
built from the finite q; the actual physical current and its
original source are unchanged.

## FSC6. Time atoms, synchronized smoothing, and the normal lift

The correction part in FSC7 acts on rho_nu^(<a). After spatial
and time smoothing with probability kernels g_e and chi_d,

    E_(e,d)(t,x)<=2(beta*chi_d)(t),
    integral rho_(nu,e,d)^(<a)(t,x)dx<=m_0+Q_0.

It follows, including all atoms of beta, that

    integral_(|a|<=L) integral E_(e,d)rho_(nu,e,d)^(<a)
          <=4L(m_0+Q_0) beta((0,T)).                (FSC12)

For the moment terms, first fix e and send d to zero. All spatially
smoothed moment and horizontal fields have finite local spacetime
mass and a uniform bound depending on e, R, M and M_0. Time
convolution consequently converges in L1, and bounded-product
estimates pass their products in L1. Choose d=d(e) so that the
moment-product error is bounded by one, or tends to zero. FSC12
is uniform in d independently. This is the same legal sequential
smoothing used in CBL; no different-time pair estimate is assumed.

For smooth F_(e,d), put

    S_(e,d)(t,x)=(t,x)+grad F_(e,d)(t,x).

Convexity makes S injective and its inverse 1-Lipschitz. Extend the
map by the identity on threshold a. Push the ENTIRE synchronized
observed current and boundary through this map, after fixed compact
localization. The horizontal mass is bounded by its original mass
plus FSC9, FSC11 and FSC12. Its vertical vector component is unchanged,
and its boundary is a zero-current, so their given total-variation
bounds are preserved. Uniform gradient bounds keep the relevant
images in one compact region. Normal-current compactness supplies
a locally normal subsequential lifted current with finite boundary.

If a physical pushback is desired, use the convex resolvent of the
limit potential as in CBL7. Uniform convergence of the inverse maps
on compact sets and the uniform current/boundary masses pay the
straight-homotopy flat error. This gives the original limiting
physical current. It does not assign arbitrary Borel data on a
collapsed fiber or identify an old chart by assertion.

## FSC7. The actual nonlinear entropy current supplies these data

This paragraph is conditional only on the exact FPE hypotheses
already stated in its source, including its actual entropy-weighted
phase equation and fixed-h moment bounds. It does not extend FPE's
law or source scope without proof. Write E=B dt mu for its positive
weighted phase measure and Q_h for its finite signed phase remainder:

    (partial_t+v partial_x)E=L_K^*E+Q_h.

Fix nonnegative smooth compact cutoffs zeta(t,x) and chi_R(v), with
chi_R supported in [-R,R]. Set nu=zeta chi_R E. Testing the exact
phase equation with chi_R and v chi_R shows that FSC1 holds, with

    q = zeta integral L_K chi_R dE
         +zeta integral chi_R dQ_h
         +integral chi_R(partial_t zeta+v partial_x zeta)dE,

    b = zeta integral L_K(v chi_R)dE
         +zeta integral v chi_R dQ_h
         +integral v chi_R(partial_t zeta+v partial_x zeta)dE. (FSC13)

These are finite signed measures. Both velocity tests are bounded
smooth; their full actual generators are bounded under the stable
upper row. Thus FSC13 requires no unbounded true velocity readout
at an entropy-source atom.

The physical threshold current for nu has the horizontal part FSC3,
vertical component

    Z_nu(t,x,a)=-zeta integral L_K(chi_R eta_a)(v)E(dt,dx,dv),
    eta_a(v)=(a-v)_+,

and boundary equal to the threshold cumulative of zeta chi_R Q_h
plus the displayed spacetime-cutoff source. This follows by the
same bounded primitive / hinge differentiation as FPE. Its vertical
mass on a compact threshold strip is finite at every stable order:

    integral_(|a|<=L) |delta_w^2(chi_R eta_a)(v)| da
                             <=C_(R,L)min(|w|^2,1). (FSC14)

For |w|<=1, integrate the distributional second derivative of
chi_R eta_a against the triangular second-difference kernel. Its
delta term integrates to at most one in a, and its remaining smooth
terms are uniformly bounded after the compact cutoffs. For |w|>1,
boundedness and compact velocity support give the second bound.
The stable integral of min(|w|^2,1) is finite. Smooth convex hinge
approximation and Tonelli justify the distributional passage.

Finally FSC4 has the pair weight B B' times the compact cutoffs.
FPE's fixed-h temporal supremum moments and the actual WCP/PWM
positive tube moments pay this by Holder: dominate B B' by the
product of the two temporal suprema, and use a tube moment strictly
above one. This is the same actual partner law, with both positive
weights retained. It is not a common conditional kernel invented
for differently weighted populations. Constants may depend on h.

Thus, in that verified FPE scope, the actual nonlinear entropy
threshold current has a paid normal lift in THIS explicitly built
weighted-source chart. No source-history restriction of the current
has yet been made.

## FSC8. The remaining chart and source obligations

This result supplies an alternative finite chart for a nonconservative
positive entropy weight. It does not prove EMD's uniform mass estimate
in the OLD unweighted physical Minty chart. In particular a Loewner
comparison of two positive Hessians does NOT by itself bound the
Euclidean derivative of their chart transition: the two matrices
need not commute. No such shortcut is used here.

TEC's exact compact-entropy work and its ordinary/collapsed pair
identification were proved in the old chart. They have not been
transferred to FSC's chart. The alternative would be a fully
reconstructed chain/source theorem using this weighted potential.
An arbitrary restriction by source age or by a Borel graph still
needs its own normal boundary and positive-subcurrent proof.

Consequently neither a favorable signed communication current nor
the additive-constant same-source entropy estimate is obtained here.
The unrestricted target remains unresolved. The new completed step
is the explicit finite-source completion, its positive mixed-line
payment, and the resulting own-chart normal lift.

## Provenance

- CBL: `trace_cemetery_convex_binary_lift.md`, base1--7 frozen at
  `92d2fb7fc3559c6b4246029dff1fe1f99e8a7f24`; its auxiliary cemetery,
  finite momentum correction, sequential smoothing and resolvent
  pushback motivate FSC2--6.
- FPE: `../2026-11-02-window/current_full_phase_reverse_entropy_balance.md`,
  `2e4c173f72fdad9b71a21afb867c032fc7fa156b`, read completely here.
- EMD: `../2026-11-02-window/current_entropy_threshold_minty_mass_debt.md`,
  `0aeedd662db594d75d37730eaaa9f16e66bfd946`, especially EMD3--5.
- TEC: `../2026-11-02-window/rank_threshold_entropy_curve_identity.md`,
  read completely here; its old-chart and positive-cohort scope is
  explicitly retained in FSC8.

The new source completion uses the finite Jordan parts of q and a
moving-CDF identity. It requires neither an external superposition
theorem nor an unjustified identification with an original path law.
