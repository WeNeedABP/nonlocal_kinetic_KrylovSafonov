# Actual phase occupation can concentrate from one fixed smooth initial law

Date: 3 November 2026. Author: `/root/alternative_mechanism`.
Status: new consequence of the audited invariant-measure construction;
independent audit requested.
This extends IM3's initially concentrated-data scope to ONE fixed smooth
compactly supported initial probability. It rules out a structural full-
phase occupation Lp bound for the unrestricted row class. It does not
refute a spatial-only estimate or the backward Holder target.

## CSI1. Statement

Fix d>=1, 0<sigma<2, strict contrast 0<lambda<Lambda, and any prescribed
0<t0<T<infinity. Fix ONE smooth compactly supported phase probability
density f0 on R^(2d), independent of N. There exist time-independent,
position-independent, increment-even kernels K_N(v,v+w), all satisfying

    lambda |w|^(-d-sigma)<=K_N(v,v+w)<=Lambda |w|^(-d-sigma),

and their literal kinetic laws X'=V, started from f0, with the following
property. There are a fixed compact phase box B and measurable sets
F_N contained in B such that

    |F_N| ->0,
    inf_(t0<=t<=T) P_N((X_t,V_t) in F_N)>=1/2
                                         for all sufficiently large N.
                                                               (CSI1.1)

Every law has a phase density for each t, by the finite-shell construction
from the common smooth initial density. Thus the actual phase occupations
on [t0,T] fail uniform integrability. For every p>1,

    integral_(t0)^T integral_B rho_N(t,z)^p dz dt ->infinity.
                                                               (CSI1.2)

The initial density norms and entropy are fixed. The same probability
concentration assertion also holds from one fixed initial phase point;
no density claim for that version is needed in this note.

## CSI2. Precisely inherited invariant-measure input

IM2, `../../invariant_measure_probe.md`, constructs for each sufficiently
large N a finite integer list n_1<...<n_N and a scalar periodic row

    k_N(v,w)=a0+eta sum_(j=1)^N
             1_(1/n_j<=|w|<2/n_j) cos(n_j v),
    a0=(lambda+Lambda)/2, eta=(Lambda-lambda)/2.

The shells are disjoint and k_N lies in [lambda,Lambda]. Its circle
process on R/(2pi Z) has a smooth invariant probability pi_N and a set
E_N on that circle satisfying

    H(E_N)<=2/(m^2 N),
    pi_N(E_N)>=1-36/(m^2 N),                          (CSI2.1)

for one fixed m=m(sigma,lambda,Lambda)>0 and Haar probability H.
The finite list may depend on the final N. No quantitative choice of
frequencies and no concentration along a single nested infinite list
is assumed. These are exactly the audited IM2 quantifiers.

For each finite list, the actual real-velocity process is constructed
from additive stable noise below its smallest selected shell and a
finite dominating Poisson proposal process above that shell. Its circle
projection is the corresponding periodic process. This existence and
the preservation of absolute continuity are the mechanisms used in IM3.

## CSI3. The inherited reset gives UNIFORM mixing from any start

The same IM Section 2 already isolates a constant reset component.
On real increments [2pi,4pi), no selected shell is present, and the
density is a0 |w|^(-1-sigma). It contains the constant increment density
a0(4pi)^(-1-sigma) on that interval. Modulo the circle, this is a uniform
DESTINATION reset at rate

    gamma=2pi a0(4pi)^(-1-sigma)>0.                   (CSI3.1)

After subtracting this channel the remaining jump kernel is nonnegative.
The remainder need not itself be increment even; it is only a valid
component of the unchanged even full process. For coupling on the circle,
use the same reset destination, not merely the same increment, for two
copies. After the first reset their states coincide and the original
finite-shell construction permits identical subsequent noises.

The reset clock has deterministic rate gamma. Therefore for every
initial circle probability nu, including a point mass,

    TV(nu P_t^N, pi_N)<=exp(-gamma t),                 (CSI3.2)

in the sup-event convention. The constant is independent of N, its
frequencies, and nu. One copy in this coupling starts from pi_N and is
stationary. This quantitative consequence is stronger than using the
reset only for uniqueness; it is the new ingredient relative to IM3.

If a given t0 is smaller than the mixing time in (CSI3.2), choose ONE
spatial velocity-period scale ell>0, independent of N, and use

    k_N^ell(v,w)=k_N(v/ell,w/ell).

All original stable ellipticity constants stay lambda,Lambda. The circle
period is 2pi ell, its invariant probability is the dilation of pi_N,
and its reset rate is gamma ell^(-sigma). Choose ell so that

    exp[-gamma ell^(-sigma)t0]<=1/8.                 (CSI3.3)

The selected scale depends on the fixed t0 and structural parameters,
not on N. With this fixed choice, every initial law obeys

    P_N(V_t modulo 2pi ell lies in ell E_N)
              >=1-36/(m^2 N)-1/8, t0<=t<=T.         (CSI3.4)

No initial invariant distribution is used in this inequality.

## CSI4. Real velocity and literal real position remain in a common box

First take d=1. Suppose the common initial support has |X0|,|V0|<=M.
The full original even stable upper row gives, uniformly in N and ell,

    P_N(sup_(0<=t<=T)|V_t|>R)<=C_(sigma,Lambda,T,M) R^(-sigma)

for R above a fixed threshold. This is the actual small/large-jump split
used in IM3 and EBR3; it does not remove the reset channel or any tail.
Choose ONE R large enough to make this probability at most 1/8. Put

    A_N={v in [-R,R]: v modulo 2pi ell lies in ell E_N},
    B_X=[-M-TR,M+TR],    F_N=B_X times A_N.

There are only finitely many velocity periods inside [-R,R], so
|A_N|<=C_(R,ell) H(E_N)->0. On the actual event sup|V|<=R,
the identity X'=V implies X_t in B_X for every t<=T. Combining this
event with (CSI3.4),

    P_N((X_t,V_t) in F_N)
       >=1-36/(m^2 N)-1/8-1/8>=1/2

for sufficiently large N and all t in [t0,T]. This is a real-space
finite-mass kinetic law. No velocity torus is substituted into v dot grad_x.

## CSI5. All dimensions use one projected coordinate

For d>1 define the FULL d-dimensional row by

    K_N(v,v+w)=k_N(v_1/ell,w_1/ell)|w|^(-d-sigma).

It is even under w->-w and has exactly the prescribed bounds. The finite
shell perturbations are supported where |w_1|>=ell/n_N, hence where
|w|>=ell/n_N; their total proposal rate is finite. The same literal
interlacing construction therefore applies in every dimension.

Integrating the row over transverse marks gives

    integral_R^(d-1) |(w_1,w_perp)|^(-d-sigma)dw_perp
                    =c_(d,sigma)|w_1|^(-1-sigma).

Thus V_1 has precisely the scalar periodic dynamics above, sped up by
the fixed constant c_(d,sigma)>0. The projected compensator depends only
on V_1 and w_1. Its finite-shell construction is unique, so the projected
law is the stated scalar one. Use reset rate c_(d,sigma)gamma ell^-sigma
in (CSI3.3).

The full vector velocity still has the structural maximal tail. Choose
a common R with failure probability <=1/8, and a common position box
using X'=V. Let F_N require only V_1 modulo 2pi ell in ell E_N, while
all other phase coordinates lie in these fixed boxes. Its phase volume
tends to zero, and the same probability estimate proves (CSI1.1).

## CSI6. Fixed smooth starts, density preservation, and the exact obstruction

For each N the constant small-jump kinetic evolution preserves absolute
continuity of a phase probability: it is free transport with determinant
one followed by a random phase translation. At each of finitely many
larger proposals, rejection multiplies the phase density by a bounded
function, and acceptance multiplies and translates it in velocity.
Conditioning on proposal histories and then averaging therefore preserves
absolute continuity from the SAME chosen f0. No derivative bound uniform
in N is asserted.

Integrating (CSI1.1) in time gives

    integral_(t0)^T integral_(F_N) rho_N >=(T-t0)/2,
    |[t0,T] times F_N| ->0.

Holder's inequality now forces (CSI1.2). More generally no fixed
superlinear density functional can be uniformly bounded on this class,
even if the bound is allowed to depend on the fixed smooth initial
density through any of its usual finite norms or entropy.

This closes the initially concentrated-data loophole of IM3 for the
FULL PHASE occupation route. It remains compatible with CGL: a positive
Gaussian observation scale can average out the progressively finer
velocity patterns. It also remains compatible with all established
backward Holder results; receiving-law concentration is a different
property. The sets F_N become small through their VELOCITY coordinate.
No concentration of the spatial-only occupations, no immutable spatial
label, and no classical backward counterexample is obtained.

## Exact source versions and review scope

* IM: `../../invariant_measure_probe.md`,
  f22ffbe3a23fadbd6957aa7de4a4d280f2e1c676, fully read, including IM2,
  IM3 and the common reset construction in Section 2.
* Its independent audit: `../../invariant_audit.md`,
  eabd7c4f40e1f9c015df9efc548ffc3e8a087607, fully read. It certified
  the earlier frozen proof at 7dac3e18f5acef5de28ac13b1845843d4e3a95c0
  and explicitly did NOT claim a fixed-Haar/smooth-start extension.
  CSI3--6 are the separate new argument for that extension.
* EBR: `../2026-11-02-evening/trace_spatial_information_expanding_receiver_ball.md`,
  58cccc89ca4faf951889cf176e478cef7756d6d1; EBR3's actual maximal-tail
  proof was read and reconstructed. It applies to these full original rows.

The invariant-measure argument is inherited, while the uniform reset
mixing, common initial law, arbitrary positive buffer, real-position
localization, and coordinate extension are proved above. No prior audit
is being relabeled as an audit of these new consequences.
