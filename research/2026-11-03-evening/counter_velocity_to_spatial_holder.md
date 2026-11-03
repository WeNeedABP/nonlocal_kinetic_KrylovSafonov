# Velocity Holder control supplies spatial Holder control

Date: 3 November 2026. Author: `/root/counterexample`.
Status: complete auxiliary candidate; independent audit requested.
Abbreviations: VSI (interpolation), CIR (central inversion).

This note strengthens VRH in two ways. Its interpolation argument
uses NO symmetry of the solution or coefficient. As a consequence,
the reflection theorem needs only f(t,x,v)=f(t,x,-v), in every
dimension, rather than separate reflections of every coordinate.
The velocity-only premise of VSI remains an extra premise for the
unrestricted saved problem. The exact target is not claimed solved.

The parameters sigma=2s, lambda,Lambda, original source cylinder,
bounded classical solution, essential source norm H, and full
velocity exterior bound M have their exact saved meanings. Put
q=1+sigma and beta_0=min(1,sigma)/4.

## VSI1. Quantitative interpolation statement

Suppose, in addition to the original equation, that for some
0<beta<=beta_0 and A>=0,

    |f(t,x,v)-f(t,x,v')|<=A |v-v'|^beta             (VSI1)

for t in [1/4,1], x in B_(3/4), and v,v' in B_(3/4).
Fixed smaller outer margins would give the same conclusion with
the corresponding constants. Set B=A+M+H and alpha=beta/q.

There are fixed structural constants C_*, kappa>0 such that for
every 0<eta<=1/4, on the target inner cylinder,

    [f(t,.,v)]_(C^alpha_x)
      <=C_* B (2kappa)^(-alpha)
                  eta^(-sigma alpha)/(1-eta^alpha).       (VSI2)

C_* and kappa can be chosen uniformly for beta in (0,beta_0].
They depend on d,sigma,Lambda and the displayed fixed margins;
the lower bound lambda is not needed for this interpolation.

For fixed eta, the displayed geometric-series factor is of
order 1/beta as beta decreases to zero. Alternatively choose

    eta=exp(-1/beta).

It lies below 1/4 in the stated beta range, and gives

    eta^(-sigma alpha)/(1-eta^alpha)
                =exp(sigma/q)/(1-exp(-1/q)).         (VSI3)

Thus VSI also gives a spatial estimate with a constant uniform
as beta decreases to zero, at the price of using exponentially
small comparison blocks in its proof. This is NOT a sharp
constant tending to one: several velocity comparisons are used.

## VSI2. Localizing the actual row before envelope contacts

Choose the same smooth velocity cutoff as VRH1: chi=1 on
B_(7/8), supported in B_(15/16), and fhat=chi f extended by
zero. No symmetry is imposed on chi f here. For source
velocities in B_(3/4), first discard the true |w|>=1/8 tail,
paying C Lambda M. Inner extremals and the classical material
derivative are continuous, so their essential-source inequalities
extend to every actual source. Restore the bounded auxiliary
fhat tail. This gives everywhere on the local source patch

    M^- fhat-H_*<=partial_t f+v.grad_x f
                                <=M^+ fhat+H_*,
    H_*=H+C Lambda M.                               (VSI4)

In particular no far-exterior continuity is required. Later
contacts lie strictly inside the cutoff's constant region.

Fix v_0 in B_(1/2), a small 0<rho<=rho_*, and a center a with
|a-v_0|<=rho. Let r=eta rho, gamma=sigma/2, and define the
single smooth well

    P_(a,r)(v)=K B r^beta
                 [(1+|v-a|^2/r^2)^(gamma/2)-1].      (VSI5)

The fixed constant K depends on d,sigma but can be chosen
independently of beta<=beta_0 and eta. Define

    m_a(t,x)=sup_v [fhat(t,x,v)-P_(a,r)(v)],
    n_a(t,x)=inf_v [fhat(t,x,v)+P_(a,r)(v)].          (VSI6)

All optimizers lie within r of a, and hence in B_(5/8) after
a fixed decrease of rho_*. To check this, compare with the
value at a. For r<=|v-a|<=1/16, (VSI1) bounds the possible
gain by B|v-a|^beta, whereas the bracket in (VSI5) is at least
c_gamma (|v-a|/r)^gamma. Since gamma>beta and the exponent
gap is bounded below by sigma/4, sufficiently large fixed K
excludes those points. At |v-a|>=1/16, boundedness excludes
them after taking rho_* sufficiently small: the penalty grows
like B r^(beta-gamma), with beta-gamma<=-sigma/4. The fixed
rho_* is uniform in beta and eta. The case B=0 is trivial.

The envelopes are attained and continuous. Their comparison
with the ORIGINAL value at v_0 is

    |m_a(t,x)-f(t,x,v_0)|<=E_rho,
    |n_a(t,x)-f(t,x,v_0)|<=E_rho,
    E_rho=(1+eta^beta)B rho^beta.                    (VSI7)

Indeed their optimizers are within r of a, their penalties
are nonnegative, and the penalty vanishes at a. Compare a
to v_0 using (VSI1).

At an optimizer v_*, the full stable action satisfies

    |L_k P_(a,r)(v_*)|<=C Lambda B r^(beta-sigma).    (VSI8)

The local Hessian has size C B r^(beta-2), and the far increment
has size C B r^(beta-gamma)|w|^gamma. Since gamma<sigma<2,
the two stable integrals prove (VSI8), with constants uniform
in beta<=beta_0. The complete nonlocal receiving slack is
nonnegative, exactly as in VRH5: at an upper contact,

    L_k fhat=L_k P_(a,r)-integral R(w)k(w)dw,
    R>=0, R(w)=O(|w|^2) near zero.

It is integrable at infinity and has a favorable sign. The
lower contact has the reverse inequality and its own analogous
nonnegative slack. No receiving term is silently discarded.

## VSI3. Transport with a quantitatively small uncertainty

Let phi touch m_a from above at (t,x), and use one of its
actual optimizers v_*. The time and position derivatives of
fhat there agree with those of phi. From (VSI4)--(VSI8),

    phi_t+v_* .grad_x phi<=F_rho,
    F_rho=C Lambda B(eta rho)^(beta-sigma)+H_*.

As |v_*-a|<eta rho, this proves the viscosity inequality

    partial_t m_a+a.grad_x m_a-eta rho|grad_x m_a|<=F_rho.
                                                          (VSI9)

Similarly the lower envelope satisfies

    partial_t n_a+a.grad_x n_a+eta rho|grad_x n_a|>=-F_rho.
                                                          (VSI10)

No reflection, pairing of optimizers, or bounded control
substitution has been made. The uncertainty eta rho is the
actual quantitative localization of the optimizing velocity.

For completeness, the elementary first-order comparison used
here says that a continuous viscosity subsolution

    u_t+a.grad u-b|grad u|<=F

satisfies

    u(t+h,x)<=sup_(|z-(x-ah)|<=bh) u(t,z)+Fh,        (VSI11)

provided the whole backward cone lies in the source patch.
Change to the frame with speed a and subtract Ft. A radial
barrier depending increasingly on |z|+b s-bh-epsilon has
nonnegative operator partial_s-b|grad_z|. Use it to make the
barrier dominate on the lateral boundary of a slightly larger
cone, add a small strictly positive time slope, and apply the
viscosity maximum test on a compact interior cylinder. A smooth
radial approximation with |grad_z |z||<=1 preserves the barrier
inequality. Sending the smoothing, time slope and epsilon to
zero gives (VSI11). Applying it to -u gives the lower comparison
with infimum for the opposite inequality. Thus no endpoint
measure comparison or stochastic controllability theorem is
being used in this first-order step.

## VSI4. One actual spatial modulus recursion

Take two target points x_+,x_- at the SAME final time t and
velocity v_0. Let their separation be at most ell. Select

    h=kappa(eta rho)^sigma,
    ell=2rho h=2kappa eta^sigma rho^q,
    a_+=v_0+(x_+-x_-)/(2h),
    a_-=v_0-(x_+-x_-)/(2h).                        (VSI12)

Then |a_+-v_0|,|a_--v_0|<=rho, and the backward centers
for the two linear cones agree EXACTLY:

    x_+-a_+h=x_--a_-h
                   =(x_++x_-)/2-v_0h=:z_0.         (VSI13)

Use (VSI11) for m_(a_+) and its lower version for n_(a_-),
both between t-h and t. The two earlier uncertainty balls
are the SAME ball B(z_0,eta rho h), whose diameter is eta ell.
Combining the two estimates with (VSI7) gives

    f(t,x_+,v_0)-f(t,x_-,v_0)
       <=osc_(z in B(z_0,eta ell/2)) f(t-h,z,v_0)
                                      +4E_rho+2F_rho h.   (VSI14)

Swapping the two endpoints gives the absolute-value version.
Choose fixed kappa>0 small enough in terms of d,sigma,Lambda.
Since beta<sigma and eta rho<1,

    4E_rho+2F_rho h<=C B rho^beta,                  (VSI15)

with C uniform in beta and eta. The collision part in this
calculation is C Lambda kappa B(eta rho)^beta; the forcing
part is H_* kappa(eta rho)^sigma and is smaller at these
scales. Thus every term is paid on the chosen physical time.

The uncertainty in (VSI14) has not been dropped or replaced
by a point. It is strictly smaller in space than the original
separation, and will be paid by an actual recursion on the
same fixed classical profile.

## VSI5. Complete time and space buffer ledger

Fix t>=1/2, v_0 in B_(1/2), and initial spatial radius R_0=1/2.
For an initial ell<=2kappa eta^sigma rho_*^q define

    ell_n=eta^n ell,
    rho_n=(ell_n/(2kappa eta^sigma))^(1/q),
    h_n=kappa(eta rho_n)^sigma,
    t_n=t-sum_(j<n) h_j,
    R_(n+1)=R_n+(|v_0|+2rho_n)h_n.                 (VSI16)

The quantities in (VSI12) for ANY pair in B_(R_n) of distance
at most ell_n are admissible. Their earlier uncertainty ball
lies in B_(R_(n+1)), and their entire comparison cones lie in
the same fixed outer position patch. These statements follow
from (VSI13), convexity of the balls, and the speeds bounded
by |v_0|+rho_n with uncertainty at most eta rho_n.

The actual elapsed time is bounded by

    sum_n h_n=h_0/(1-eta^(sigma/q))
         <=kappa rho_*^sigma/(1-4^(-sigma/q)).       (VSI17)

After a fixed decrease of rho_* the elapsed time and the sum
of the radius increments in (VSI16) are each at most 1/16.
Thus t_n>=3/8 and R_n<=5/8 for every n. The same choice also
permits R_0=5/8 and t>=7/16: then R_n<=11/16<3/4 and
t_n>=3/8. This slightly enlarged output patch will be used
for the temporal consequence below. All velocity
optimizers, full receiving-tail localizations and time/space
cones stay within their already stated original margins.

Let omega_n be the supremum of |f(t_n,x,v_0)-f(t_n,y,v_0)|
over x,y in B_(R_n), |x-y|<=ell_n. The exact recursion is

    omega_n<=omega_(n+1)+C B rho_n^beta.             (VSI18)

All the space-time arguments remain in a compact classical
patch. For this INDIVIDUAL fixed solution, continuity implies
omega_n tends to zero as ell_n tends to zero, uniformly even
though t_n and R_n vary in that compact patch. This individual
modulus is used only to make the terminal term vanish; it does
not enter the structural estimate. Summing (VSI18) gives

    omega_0<=C B rho_0^beta/(1-eta^(beta/q))
       =C B (2kappa)^(-alpha)
                    eta^(-sigma alpha)ell^alpha/(1-eta^alpha).
                                                          (VSI19)

If ell exceeds the threshold in (VSI16), boundedness gives
the same estimate after enlarging C_* by a fixed factor:
the threshold to power -alpha is

    (2kappa)^(-alpha)eta^(-sigma alpha)rho_*^(-beta),

and rho_*^(-beta)<=rho_*^(-beta_0) is uniform. This proves
(VSI2), including its uniform-in-beta option (VSI3).

## VSI6. Temporal consequence and exact reduction of the target

The same single-center envelopes with a=v_0 compare along
the ACTUAL kinetic line x+v_0h. Use a well width r directly;
the comparison with f(t,x,v_0) now costs only B r^beta,
because the center is exactly v_0. The earlier uncertainty
balls have radius r h. Take h=kappa r^sigma and use the
spatial estimate on the enlarged patch recorded in VSI5.
Equations (VSI7)--(VSI11) then give a structural bound

    |f(t+h,x+v_0h,v_0)-f(t,x,v_0)|<=C B h^(beta/sigma)
                                                          (VSI20)

on fixed smaller patches, including the required comparisons
for the original target cylinder. Fixed eta in VSI2 is enough
for this claim. The choice (VSI3) keeps its constants uniform
in beta, because the spatial-radius term is

    (r h)^alpha=kappa^alpha r^beta.

The time comparison only needs r<=rho_*, with no exponentially
small eta restriction. For small h, |v_0|<=1/2 keeps its
characteristic endpoints inside the enlarged position patch.
Larger time increments are paid by boundedness. Combining (VSI20)
with the spatial estimate at the displacement v_0h gives
fixed-position time exponent alpha=beta/q, and hence the full
Euclidean C^alpha estimate under the sole extra premise (VSI1).

Consequently a structural velocity-only Holder estimate, with
any fixed beta>0 on a suitable outer interior patch, would
suffice to resolve the exact target. This is a reduction, not
such an estimate: the original unrestricted equation has not
been proved to imply (VSI1). The uniform-in-small-beta constant
does not tend to one, and cannot simply be inserted as the
authoritative sharp modulus in a sharp-contact contradiction.

## CIR1. Central velocity inversion suffices

Assume only

    f(t,x,-v)=f(t,x,v)                              (CIR1)

throughout the original source cylinder, in arbitrary dimension.
No individual coordinate reflection, radiality, or coefficient
symmetry in the source velocity is required. The localized
auxiliary fhat is centrally even. At the two actual sources
v and -v, the full Pucci extremals agree by reflection of the
increment variable. The time and position derivatives of f
also agree. Averaging (VSI4) at these two sources therefore
gives, for each fixed x,

    M^- fhat-H_*<=partial_t fhat<=M^+ fhat+H_*.

VRH2--4 supply a SELF-CONTAINED ordinary parabolic estimate
for this sandwich, using only finite-cutoff chains on the fixed
classical fhat, the finite common velocity-reset correction,
actual exit/time faces, and cutoff-before-gap limits. To obtain
precisely the outer patch in VSI1, run that identical proof
with cutoff equal to one on B_(15/16) and supported in
B_(31/32), source velocities in B_(7/8), output velocities
in B_(3/4), and the same T_0=1/16 for t>=1/4. The discarded
true-tail margin is now 1/16. Every source remains in the
original cylinder, and all constants change only structurally.
Choose its exponent smaller if necessary so beta<=beta_0.
It proves (VSI1) with A<=C(M+H). VSI then proves the full
spatial conclusion. The ordinary parabolic theorem additionally
gives the stronger fixed-position time exponent beta/sigma.

Thus centrally velocity-even solutions satisfy

    |f(t,x,v)-f(t',x',v')|
        <=C(M+H){|v-v'|^beta+|x-x'|^(beta/q)
                                         +|t-t'|^(beta/sigma)}.
                                                          (CIR2)

All constants are structural. Its Euclidean exponent is beta/q.
The argument uses no derivative bounds of the particular
solution in the final estimate. The individual classical
derivatives and continuity moduli appear only in the cutoff
and infinite-recursion limits, where they vanish.

## CIR2. Exact dependency and limitations

PROVENANCE RECONCILIATION. After writing VSI, the parent recovered
`../../velocity_modulus_interpolation_20261025.md`, Git blob
`5ac0e9e16884740a83678312b98953d597b4e08d`. I then read its
COMPLETE statement and proof and imported it byte-exactly.
VM25.1--4 already prove the full-class velocity-only Holder
premise implies spatial and joint Euclidean Holder regularity,
with precisely the exponent beta/(1+sigma). Its transport
rectangle and radius absorption are different from VSI's
deterministic optimizing-velocity cones and shrinking-modulus
recursion. Thus VSI is a new self-contained mechanism and
explicit quantitative ledger, NOT a new implication or a new
solution class beyond VM25.

The uniform-small-beta refinement should not be treated as an
established separation from VM25 either. Tracking its stable
moments uniformly for beta in (0,beta_0] and choosing its
rectangle parameter epsilon=exp(-C/beta) keeps epsilon^(-beta)
bounded, while fixing the absorption coefficient. Its actual
large-separation threshold, raised only to beta/(1+sigma), has
the same bounded power factor. This is consistent with the
explicit uniform constant proved in VSI2--5. VM25 already
warns that substituting interpolation into the available first
velocity-capture estimate does not supply a contraction; VSI
does not remove that warning.

The frozen ordinary-parabolic proof used above is VRH2--4 in
`counter_coordinate_reflection_holder.md`, Git blob
`f2a66a35848715c473ec6dbdd1126d4cbf7a92a5`.
Its coordinatewise-reflection theorem remains a valid narrower
result; none of its frozen statements has been changed here.

CIR is a broader proper-class theorem, while VSI is a general
conditional regularity reduction. The unrestricted target and
WCR's actual slow-encounter frequency gate remain unresolved.
An occupation-weighted receiving-energy bound has not been
upgraded to the uniform velocity premise in VSI1. Likewise,
small amplitude of a reflection defect is not assumed to
control its spatial derivative or nonlocal row action.
