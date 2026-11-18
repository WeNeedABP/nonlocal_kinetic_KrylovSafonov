# Unweighted adaptive Shannon entropy with a paid common logit test

Date: 2026-11-18 UTC. Author: /root/native_current, following /root's
combination of the stopped and age-adaptive branches.
Identifier: UAS31, version 2.
Version 1 is preserved at blob
a7862651a2ecf58f4b7192e8ab49f5b8bcdd8054.
Version 2 enlarges the allowed adaptive exponent to 0<kappa<1.
The unweighted law has no receiving cross or positive h source,
so only horizon integrability of r^(-kappa) and the compact
exponent B_0+kappa-1 remain. These hold throughout this range.
Status: proposed complete conditional original-law reduction;
independent audit requested. The integrated spatial sign is open.

This combines the actual SFC stop with AGE's positive adaptive noise.
It removes the exponential feature and padding while retaining a
paid COMMON noisy logit test on both original tags. A kernel-based
argument also improves the raw spatial covariance replacement:
its horizon-integrated error is O(alpha log squared), uniformly
in the noise floor, rather than an inverse-noise power loss.

## 1. Exact sources and common stopped experiment

The complete inputs are:

- SFC31 v2, fd11b574902e2ad5e14f024ed8f0aa09d5845363;
- NUS31 v1, 2278621ded344fc5c70cff66594ce163b0b58183;
- AGE31 v2, 7bc93131c84e6cd1bd49d26b0595a0e4621e9e67;
- RSD31 v2, 7b16e55cb77dec90364c72eb79e4cc06d76b359c;
- RWT31 v3, 6e7ac0164355263ec1f7467ffa4e264466315ad6;
- FSO31 v3, 886f185b8dce8a461e410146edb7e2fae466f03c.

All statements below use the SAME original CPB/NFC law stopped at
the actual fold threshold, actual own-branch failure, original
box and one fixed velocity boundary M. The actual stop and
decoder do not depend on the observation horizon. There is no
h weight. The complete receiving probability is at most

    p_alpha+C M^(-sigma)+o_j(1),
    p_alpha=C_K/log(1/alpha)+C alpha,                    (UAS1)

when L=(K/16)log(1/alpha). Every simultaneous exit is counted once.

Use a good base t_0 selected by RSD's original unweighted decoder
error and a fixed compact horizon interval J above it. Put H_0=T_+-t_0,
r=T-t and r_f=alpha^(sigma K). The original live populations are

    P_i=K_r*mu_i,    P=P_0+P_1,    u=P_1/P.

Both tag masses stay above a fixed positive constant. The original
row q is still increment-even between fixed q_0,q_1. The full stable
copy amplitude satisfies 0<a<=q_0/8.

Fix 0<epsilon<=1/4 and 0<kappa<1, and put

    delta(r)=epsilon(r/H_0)^kappa,
    Psi_r(u)=H(delta(r)+(1-2delta(r))u),
    E_delta(t,T)=integral P Psi_r(u)dy.                  (UAS2)

The noise changes only the risk functional; no physical bit is
flipped and no new path law is constructed.

## 2. Exact current, actual receipts, and de-noising

For the ORIGINAL sender numerators N_i=K_r*(q_w mu_i), define
N=N_0+N_1 and W=N_1-uN. As in NSH and AGE,

    D_delta=integral integral N
            KL(Ber(z_delta(u))||Ber(z_delta(u')))dy nu(dw),
    X_delta=(1/2)integral integral
                     W delta_w^2[Psi_r'(u)]dy nu(dw),
    D_copy,delta=integral integral a P
            KL(Ber(z_delta(u))||Ber(z_delta(u')))dy nu(dw).

Then D_copy,delta<=D_delta/8, and the exact current is

    dE_delta=[X_delta+D_delta-D_copy,delta]dt
                        -ell_noise(t,T)dt-dmathcalR_delta^T. (UAS3)

There is NO field source, receiving cross, padding debit, or
subtracted mass offset. All real physical marks are retained.
The entropy removal is its genuine finite secant at an atom.

The original first variations beta_i^delta are between zero and
L(r)=log(1/epsilon)+kappa log(H_0/r). Therefore the actual horizon
integral pays all removals linearly:

    integral_J mathcalR_delta^T dT
       <=C_(epsilon,kappa,J)[p_alpha+M^(-sigma)]+o_j(1).  (UAS4)

This also pays far receiving velocities because the score is
globally bounded at each positive r. The weight L(r) is integrated
in the genuine terminal horizon before the positive removal
measure; no worst-floor logarithm is introduced.

The explicit de-noising term is nonnegative and obeys

    integral_J integral ell_noise dt dT
                              <=m_* |J| H(epsilon),     (UAS5)

by AGE8. This real cost is kept. It can be made an arbitrarily
small fraction of the fixed coarse gap by fixing epsilon small.

## 3. Coarse and fine faces

The common fixed tight core gives a positive coarse overlap
independent of alpha and of a subsequently larger velocity stop.
Binary entropy dominates its Brier overlap. Initial/good-base
removals cost at most the fixed coarse score bound times their
actual mass. Thus the coarse entropy remains at least e_0>0
after the parameters are selected.

NUS's full stable central-noise separation argument gives, for
every fixed 0<beta<sigma,

    E_delta(T-r_f,T)
       <=C alpha^(beta K/4)
             +m_* H(epsilon(r_f/H_0)^kappa)+o_j(1).      (UAS6)

This vanishes for every fixed K>0 after the original classical
passage. The live band and separation are genuine SFC consequences;
the observer-tail deletion in proving UAS6 is only an upper-bound
calculation, not an extra physical stop.

## 4. Uniform paired logit bound and raw spatial replacement

This improves the inverse-noise estimate in AGE12. Define the
noisy component densities

    P_delta,0=(1-delta)P_0+delta P_1,
    P_delta,1=delta P_0+(1-delta)P_1.

The derivative of the noisy entropy is exactly

    Psi_delta'(u)
         =(1-2delta)log(P_delta,0/P_delta,1).             (UAS7)

At each frozen age these are positive mixtures of the same
full stable kernel and the same fixed-compact live priors.
Their masses have a common positive lower bound, uniformly for
0<=delta<=1/4. Consequently NUS's EACH-population relative
derivative and global logarithmic growth arguments apply to
P_delta,0 and P_delta,1 with constants independent of delta.

In particular, for a live original source z,

    integral K_r(y-Xi_rz)
       integral |delta_w^2[Psi_delta'(u)](y)|nu(dw)dy
                      <=C L_M ell(r)/r,                (UAS8)

where L_M=1+log(2+M), ell(r)=1+log(H_0/r).
For small marks this uses the relative second derivatives of
log P_delta,j, not a bound on Psi_delta''' as a function of u.
For large marks it uses the full logarithmic kernel moment,
including both translated receivers. No derivative of the
measurable physical row is taken.

Let g(t,x) be RSD's one common raw spatial decoder, and replace I
by g ONLY in W. The original posterior, physical production and
copy production remain unchanged. RSD's original error satisfies

    integral bar e_*(t)dt
       =integral sum_i integral |I-g|dmu_i dt
                                      <=C_M alpha+o_j(1).

Pair the even physical marks before estimating, apply UAS8, and
integrate horizons first. The result is

    integral_J integral |X_delta-X_delta^g|dt dT
             <=C_M alpha[1+log(H_0/r_f)]^2+o_j(1).       (UAS9)

This is uniform in epsilon and delta, including an adaptive delta.
The only dependence on fixed parameters is through the original
source compact and structural kernel bounds. The same argument
also applies to AGE's h-weighted compact-source populations,
provided their original positive tag-mass bounds are retained.
It replaces AGE12 as a stronger optional estimate; it changes no
source allocation there.

## 5. A common noisy logit material test is paid

Let each original tag carry any fixed linear combination of the
two noisy scores. In particular choose

    b_0(r,u)=b_1(r,u)=beta_1^delta-beta_0^delta
                             =Psi_delta'(u),
    phi^T(t,z)=integral K_r(y-Xi_rz)Psi_delta'(u(t,y))dy.

This is the COMMON noisy logit, not NUT's matching-tag-only
zero-noise statement. For each positive adaptive floor, the
finite bounds from AGE13 are

    ||partial_u b_i||<=C epsilon^(-1)(H_0/r)^kappa,
    |partial_t b_i|_(u fixed)<=C kappa/r,
    1+||b_i||<=C[1+log(1/epsilon)+kappa log(H_0/r)].

Apply AGE's weighted RWT proof with h=1. The receiving cross and
positive h source are identically absent. The compact population
variation contributes
C alpha r_f^(-(B_0+kappa-1)), where
B_0=2d+2d/sigma+2sigma+3. Actual source/box/fold/branch/M removal
secants cost their real mass times the horizon-integrable weight
r^(-kappa). The true output-generator tail costs C R_out^(-sigma),
because r^(-kappa) is integrable. Frozen-kernel, explicit-noise,
good-base and averaged-fine errors cost at most C alpha ell(r_f)^2.

Consequently

    |integral_J integral_(t_0)^(T-r_f)
                integral phi^T(t,z) Tg(t,x) d(mu_0+mu_1)dt dT|
       <=C_(epsilon,kappa,M,R_out)
             [alpha r_f^(-(B_0+kappa-1))
                            +alpha ell(r_f)^2]
         +C_(epsilon,kappa)
             [p_alpha+M^(-sigma)+R_out^(-sigma)]
         +o_j(1).                                      (UAS10)

The absolute value is outside the complete signed integral.
There is no estimate of absolute Tg or of a copied physical
receiving trace. All priors remain on the actual stopped law.

The same proof covers the other fixed score combinations stated
in AGE. It does NOT assert a uniform epsilon-down-to-zero bound
for cross-tag log odds. Epsilon is fixed first. The simple choice
sigma K B_0<1 makes all displayed small-alpha terms vanish.

## 6. Parameter order and the surviving sign problem

Fix epsilon so that UAS5 is a small fraction of the coarse gap,
then fix kappa in (0,1). Choose M large enough to pay UAS4 and
the fixed-removal part of UAS10. Choose a finite output cutoff
above the source compact to pay its tail. Fix any sufficiently
small K>0 with sigma K B_0<1. Take the original classical stage
first at fixed alpha and these parameters, then alpha down to
zero. The native fold/branch removal p_alpha vanishes, as do
UAS6, UAS9 and the small-alpha terms in UAS10.

A sufficient remaining estimate is

    integral_J integral_(t_0)^(T-r_f)
                    [X_delta^g+(7/8)D_delta]dt dT
                 >=-an arbitrarily small fixed payment-o_alpha(1).
                                                               (UAS11)

One may retain the exact D_delta-D_copy,delta instead of
7D_delta/8. If UAS11 were proved, UAS3 with its true faces and
explicit UAS4--5 payments would contradict the coarse gap.

UAS11 has not been proved. The advantage is a simpler complete
history formulation with an actual common noisy-logit material
test and no carried h, source, padding or changed law. The
native work pays the spatial replacement; it is not an extra
positive source in this unweighted entropy current.

