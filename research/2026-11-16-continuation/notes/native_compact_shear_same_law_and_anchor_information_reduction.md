# Compact shears on one native law isolate the anchor-information term

Date: 2026-11-16 UTC. Author: `/root/native_current`.
Identifier: **CSL**, version 1.
Status: auxiliary same-law reduction; independent audit requested.
Scope: d=1, the literal GSL later sources and the original native
g-ground continuation. The final anchor-information gate remains open.

The parent proposed broad shears concentrated around a much larger
positive center. One can implement this without building a new g=1
native source chain: keep the existing original g-ground law for every
shear. Bounded shear profiles still have paid true terminal fidelity.
The full collision current and the conditional-shear flux then have
arbitrarily small absolute bounds. This removes those two currents
from this alternative ensemble, but does not remove the exact upper-
anchor score. No target theorem is claimed.

## 1. Literal law and auxiliary profile

Use the GSL source measures

    B_i(ds,dx,dv)=kappa 1_(I_src)(s)ds mu_i^X(s,dx)eta(v)dv,
    eta(v)=r(v)g_*(v)/a_*,
    r(v)=c< v >^(-1-sigma),  g_*=epsilon_0 r.       (CSL1)

The original immutable colors, counted source budget d_src, per-color
compact spatial lower mass, and conditional future native work are
exactly GSL3--8. Continue every source by the SAME original natural
law q^g, independently of the subsequently sampled auxiliary shear.
At positive physical cutoff its actual row is

    a_v(w)=q(r,x,v,w)g_*(v+w)/g_*(v), |w|>delta.   (CSL2)

The multiplier q is original-even. The natural row a_v generally is
not even. Its full canonical drift is retained by this literal cutoff
and its paired limit; it will not be discarded in an estimate.

Choose a fixed nonnegative smooth psi supported in [-1,1], with
integral one and psi>=c>0 on [-1/2,1/2]. For R>=1 and E>=4R put

    pi_(E,R)(e)=R^(-1)psi((e-E)/R),
    chi_(E,R)(e)=pi_(E,R)(e)/e^2.                 (CSL3)

The second expression is extended by zero off the positive support.
All shears lie in [E-R,E+R]. There is no e-ground change of physical
law and no source multiplier rho_e in this construction.

Retain every true anchor s<T<B with weight B-T, and observe

    Y_r=(X_r-(T-r)e,V_r+e), s<=r<=T.              (CSL4)

The true exit is r=T; kinetic drift in Y is exactly Y_v. Put L=B-r
and xi=(T-r)e. At a fixed original path the live density in these
parameters is

    m_(r,xi)(e)=chi_(E,R)(e)(Le-xi)_+, xi>0.       (CSL5)

Thus the physical path law is entirely independent of (e,xi). Unlike
OAH, the compact profile does not satisfy a uniform pointwise hinge
adjoint bound: pinched slices remain possible. The integrated estimate
below is the appropriate replacement.

## 2. Uniform physical velocity tails for these literal descendants

NLA7's exact prefix formula, now started from any later source with
receiver eta, gives relative to the original q-cutoff law started
with velocity density r

    Z_r^g=g_*(V_r)/a_* exp[-int_s^r V_(q,delta)(u,Z_u)du],
    |V_(q,delta)|<=C.                             (CSL6)

The source's original spatial measure is unchanged. Since r is a
probability density and the potential is uniformly bounded, this
implies, for each such source and elapsed time in the fixed horizon,

    Q^g(|V_r|>V)<=C sup_(|v|>V)g_*(v)
                 <=C< V >^(-1-sigma).            (CSL7)

The same estimate holds after integrating the literal finite source
mass. It is uniform in delta and the native index. This is the retained
endpoint-ground estimate, not a first-moment claim about the original
stable law. The cutoff potential bound follows by the same paired
small-mark and full-tail estimates used for the full potential.

## 3. The coarse birth entropy has a uniform positive floor

Fix two positive ages 0<a<b such that [s+a,s+b] lies inside (s,B)
for every s in I_src, and B-(s+b)>=c_B>0. Restrict the source spatial
coordinates to |x|<=X0, where GSL8 supplies mass at least m0 for
each color, and source velocities to a fixed compact interval on
which eta has positive integral.

At a source time s the exact observed birth density is

    b_i(s,y,z)=kappa int mu_i^X(s,dx) int eta(v)
       pi_(E,R)(z-v) [B-s-(x-y)/(z-v)]/(z-v)
       1_(0<(x-y)/(z-v)<B-s) dv.                 (CSL8)

This follows by setting e=z-v and T-s=(x-y)/e. All e in the
retained region are positive, so the Jacobian is 1/e.

Take z in [E-R/4,E+R/4] and R large enough to absorb the fixed
compact source velocities. Then pi(z-v)>=c/R. Choose fixed
a<a'<b'<b and take y in [-Eb',-Ea']. If E/R and E/X0 are
sufficiently large, uniformly over the retained x,v,z,

    a <= (x-y)/(z-v) <= b,
    (z-v)^(-1)>=c/E.

Hence each color density is at least c/(ER) on a common receiving
set of measure at least c ER. The constant depends on the fixed
source and age geometry, not on R,E once these inequalities hold.
For LBE's clipped homogeneous entropy at any fixed eta in (0,1/4],

    int_(I_src) int Phi_eta(b_0,b_1)dy dz ds >=c_eta>0,
                                                               (CSL9)

uniformly as R grows and E/R grows. Thus the large center does not
erase the coarse face. It moves its receiving set and lowers its
pointwise density by the reciprocal volume, leaving a fixed total
entropy injection.

## 4. The full collision current is additively small

Let ||.||_1 below integrate (e,xi) on R times (0,infinity). From
CSL5 and the compact profile derivative bounds,

    ||m||_1=L^2/2,
    |D_e m|(R x (0,infinity))<=C L^2/R,
    |D_e^2 m|(R x (0,infinity))<=C L^2/R^2.         (CSL10)

For example D_e^2 m has terms chi''(Le-xi)_+,
2L chi'1_(0<xi<Le), and L^2 chi delta_(Le)(d xi).
After xi integration their total variations contain e^2|chi''|,
e|chi'| and chi; CSL3 bounds these by C/R^2 after integration.
The hinge contribution is included. These estimates require only
E>=4R and have no growing constant in E.

Freeze one actual path's v,x and q. Its parameter adjoint is

    A_(v,delta)^* m(e,xi)
       =int_(|w|>delta) a_v(w)[m(e-w,xi)-m(e,xi)]nu(dw).
                                                               (CSL11)

For |w|<=1, pair q's original even marks. The symmetric ground-ratio
part multiplies a centered second difference of m. The antisymmetric
part has size at most C|w| and multiplies a first difference. CSL10
therefore bounds the integrated small-mark contribution by C L^2/R,
uniformly in the actual v. This term includes the natural drift.

On |v|<=V the ground ratio is bounded by C_V for every w. Translation
in e and CSL10 give

    ||m(.-w,.)-m||_1<=C L^2 min(1,|w|/R).

Integrating |w|>1 yields

    ||A_(v,delta)^*m||_1 <=C_V L^2 omega_sigma(R), |v|<=V,
    omega_sigma(R)=R^(-sigma)                     if sigma<1,
                    log(2R)/R                    if sigma=1,
                    R^(-1)                       if sigma>1.   (CSL12)

For arbitrary v, the uniform natural large-mark total rate instead
gives the rough bound C L^2; the same small-mark estimate still
holds. Combining this with CSL7 and summing actual paths and times
proves the uniform observed collision variation bound

    int_0^B ||F_i(r)||_1 dr
       <=C S [C_V omega_sigma(R)+< V >^(-1-sigma)],               (CSL13)

where S bounds the original total source mass. Every original
physical mark is included. V is chosen first, then R; E does not
enter the right side except through E>=4R.

The bounded entropy scores give, for the exact Bayes collision term,

    int_0^B |Collision_eta(r)|dr
       <=C S L_eta [C_V omega_sigma(R)+< V >^(-1-sigma)].          (CSL14)

This is a small absolute error at fixed eta, not a pointwise
same-entropy bound, and it is uniform in the physical cutoff and
individual native coefficient derivatives.

## 5. The e-prior flux is uniformly small, including the exit boundary

Let g_i be the live observed densities, and let g_i^(1) have one
extra factor e. Let K_i use anchor weight one instead of B-T, and
let l_i be the true exit densities, with weight B-r. Exact integration
in the remaining age gives

    partial_y g_i^(1)=K_i-l_i.                   (CSL15)

At each positive cutoff these terms have densities for almost every
r by the same finite-history/source-velocity Jacobians as LBE.
The total variation of the right side is at most 2L times the
original live path/source mass. In particular its bound is
independent of E, although g_i^(1) itself has mass of order E.

Let p be the posterior of g and ptilde that of g^(1). Since the
support of e is [E-R,E+R],

    (E-R)g_i<=g_i^(1)<=(E+R)g_i.

For every nonzero posterior component, ptilde_i/p_i lies between
kappa_E^(-1) and kappa_E, where kappa_E=(E+R)/(E-R). Adding the
same eta floor preserves this multiplicative comparison. LBE3's
score coefficients have total absolute weight (1-2eta)+2eta=1, so

    |gamma_i(p)-gamma_i(ptilde)|<=log kappa_E<=C R/E.             (CSL16)

This bound is uniform in eta. Zero components cause no problem:
the corresponding components of both posteriors are zero.

The Sobolev perspective chain rule applied to g^(1), followed by
CSL15, gives the exact flux expression and bound

    F_eta(r)=sum_i int gamma_i(p)partial_y g_i^(1)
       =sum_i int [gamma_i(p)-gamma_i(ptilde)]partial_y g_i^(1),
    int_0^B |F_eta(r)|dr<=C S R/E.                (CSL17)

There is no shear-tail exception here: the profile is actually compact.
A small total tail mass for a positive unbounded profile would not
justify CSL16 on the exit boundary, where the live density may be
small. The compact-support choice is essential to this particular
uniform posterior comparison.

## 6. True terminal fidelity stays native at every fixed profile

For every fixed finite E,R there is C_(E,R)<infinity such that

    pi_(E,R)(e)<=C_(E,R) p_a(e)g_*(v+e)/g_*(v)
                      for all v,e,               (CSL18)

where p_a is one fixed positive stable density. Indeed pi has
bounded compact support, p_a is positive there, and the Student
ratio has a positive lower bound uniform in v on a bounded e set.
For this ground the lower bound is polynomial in <e>^(-1-sigma).

At the true face r=T the spatial offset is zero. Apply CSL18 to
the nonnegative common native harmonic own-bit error U_i(T,X,V+e),
then use GSL19's weighted velocity smoothing bound and GSL3's
conditional future work after each literal source. Integrating true
anchors with weight B-T gives, after the legal fixed-stage cutoff
passage,

    int_0^B int l_i(r,Y)U_i(r,Y)dY dr
                           <=C_(E,R)d_src.        (CSL19)

The original q^g source law is precisely the law on which GSL19
is paid. No comparison to an e-ground continuation is needed.
The cutoff-to-full passage fixes E,R and the native stage first,
as in FCL; it does not require a uniform coefficient modulus.
Thus the integrated entropy of the EXIT posterior tends to zero
in the prescribed native limits at every fixed profile.

All auxiliary choices V,R,E are made before those native limits.
One cannot let them grow against an unknown convergence rate in
d_src. Their possibly large terminal constant is harmless only
in this stated fixed-parameter order.

## 7. Exact reduction and the surviving anchor-information gate

The common kinetic transport cancels in the live entropy chain.
Substitute CSL15 into its literal exit term, retaining all anchors:

    R_eta'=BirthScore+Collision_eta+F_eta-KScore_eta,
    KScore_eta=sum_i int K_i gamma_i(p)>=0.        (CSL20)

The live population is empty at r=0 and r=B. BirthScore is at
least the positive quantity in CSL9. First choose V large, then R
large, then E/R large. CSL14 and CSL17 make their integrated errors
smaller than any prescribed fraction of c_eta, while CSL9 remains
uniform. Therefore

    int_0^B KScore_eta dr >=c_eta-o_(V,R,E)(1).    (CSL21)

This is a necessary anchor-information debit, not a contradiction.
Its kernel quotient is still

    [anchor weight 1]/[anchor weight B-T]=1/(B-T),

unbounded near the true upper anchor. Even when e is exactly a
constant and the conditional-shear flux vanishes, KScore need not
be a small multiple of R_eta. It represents observation resolution
lost as the remaining anchor interval contracts.

Equivalently, CSL15 and CSL17 show ExitScore=KScore-F_eta. Native
fidelity CSL19 pays only the exit vector's OWN entropy; the remaining
live-versus-exit Bregman defect must retain the positive debit in
CSL21. The current and shear-prior pieces have been isolated from
that final obstruction. Paying this anchor-information term, with
the correct terminal chronology, is still a new mathematical task.

## Exact source and audit bindings

GSL v1, `../../2026-11-15-continuation/notes/spatial_ground_conjugated_galilean_shear_and_native_row_defect.md`,
blob `03a0b2b480ae49193e12665f8cb1baeb61fc7044`, and matching audit
`../../2026-11-15-continuation/audits/root_audit_ground_conjugated_shear_defect.md`,
blob `d788985cb6cf7b6304a5855c1c47ba1e9b29ac6c`.
NLA v2, `../../2026-11-13-continuation/notes/natural_law_classical_reward_adjoint_and_linear_recent_fidelity.md`,
blob `a0b78dd9cf86ae5c47327a3028c7754b878fd8e9`, and its matching
audit blob `6b7015a0133bbf424508c04e403df55020babf74`, were reopened
in full for the exact source receiver and prefix tail identity.
The finite-cutoff passage is FCL v1, blob
`c660ddcf041cbbd39a7383a1761c5e98a535857f`, with matching audit
`540c85143c4e219538c165671a4916a602a68ec5`.
The clipped perspective and density/chain conventions are LBE v1,
blob `be9aeab9a924aa015c31f7709c6ef603f539b709`.

The parent proposed the narrow-relative-width shear comparison and
emphasized that the upper-anchor term survives even with deterministic
e. This note supplies the existing-law implementation, uniform source
floor, full non-even natural-current bound, exact compact posterior
comparison and fixed-parameter native terminal payment. Independent
audit is requested.
