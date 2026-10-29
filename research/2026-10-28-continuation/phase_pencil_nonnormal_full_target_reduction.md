# Uniform nilpotent focal estimates imply the full lower-dimensional target

Date: 2026-10-28. Author: `/root/lph_audit`, following the root's
all-dimensional extension of the original NFE encoding.
Status: complete conditional implication; independent audit requested.
The implication does not prove its higher-dimensional premise and does
not resolve or refute the unrestricted target.

## NFR1. Exact implication, with no base-regularity restriction left over

Fix m>=1, sigma=2s in (0,2), and 0<lambda<=Lambda. Put d=2m and

    c_(m,sigma)=integral_(R^m)
                        (1+|z|^2)^(-(2m+sigma)/2) dz.

For N>=1 consider the real nonnormal focal matrices

    S_N = [[0,N I_m],[0,0]].

Assume the COMPLETE authoritative Holder estimate in dimension d,
with stable constants lambda/c_(m,sigma), Lambda/c_(m,sigma), holds
UNIFORMLY in N and in all Borel kernels of the proper focal form

    k_N(t,x,v,w)=kappa_N(t,x+(S_N-t I_d)v,w).         (NFR1.1)

Then the COMPLETE unrestricted authoritative estimate holds in
dimension m for all Borel increment-even stable kernels with constants
lambda,Lambda, including the original classical convention, bounded
measurable exterior values, bounded source, domains and quantifiers.
The conclusion has a positive exponent and a constant depending only
on m,s,lambda,Lambda.

It is enough to assume the premise for this single unbounded sequence
of nilpotent matrices. A theorem uniform over all arbitrary real
focal matrices would in particular have that premise.

The original `nonnormal_focal_nilpotent_encoding.md` (NFE), source
`deafb636cca9f0364ae44874246b813cfcda5e7c`, proves the two-dimensional
encoding for base-Lipschitz amplitudes. The unrestricted-interface
input here is LAR,
`phase_pencil_lipschitz_amplitude_reduction.md`, source
`3eff0f0e04d5e4cc4e589cece157b439af17d12e`, independently audited by
`/root/ihl_audit` with verdict NO_GAP_FOUND. The original NFE remains
unchanged as a separately scoped source.

## NFR2. Start with the sufficient regular-amplitude local class

By LAR, it suffices to prove a structural m-dimensional estimate for
localized bounded functions g that are globally phase-classical with
compact velocity support on a neighborhood of the unit time strip,
and solve the unit-cylinder equation with an amplitude

    a(t,x,v,u) in [lambda,Lambda],
    a(t,x,v,u)=a(t,x,v,-u),

globally Lipschitz in base (t,x,v), uniformly over u!=0. Its finite
Lipschitz constant L and g's finite individual Hessian bound are NOT
allowed to enter the resulting Holder constant. The source h may be
the one selected by LAR; no equality with the original Borel amplitude
is required. Values at u=0 can be assigned any amplitude in the interval.

We will prove the asserted estimate for this class with constants
independent of L and the Hessian bound, then invoke the already paid
localization and patch-covering step of LAR.

## NFR3. Exact focal recovery and stable dimensional integration

Split x=(x_A,x_B), v=(v_A,v_B), and w=(w_A,w_B) into m-dimensional
blocks. The focal coordinate z=x+(S_N-t I)v satisfies

    z_A=x_A+N v_B-t v_A,
    z_B=x_B-t v_B.

The following functions depend only on (t,z):

    B_N(t,z)=z_A/N,
    A_N(t,z)=z_B+(t/N)z_A.

At the physical phase base they equal

    B_N=v_B+x_A/N-t v_A/N,
    A_N=x_B+(t/N)x_A-(t^2/N)v_A.                     (NFR3.1)

Hence `|A_N-x_B|+|B_N-v_B|<=C/N` uniformly on the entire unit
d-dimensional equation cylinder. Define

    kappa_N(t,z,(w_A,w_B))
       =c_(m,sigma)^(-1)
          a(t,A_N(t,z),B_N(t,z),w_B)
                             |(w_A,w_B)|^(-2m-sigma). (NFR3.2)

This is Borel, even in the full increment, and satisfies the required
d-dimensional stable bounds uniformly in N. It has exactly the focal
form (NFR1.1), with no additional independent velocity argument.
The global base extension of a pays the small excursions of A_N,B_N
beyond the m-dimensional equation cylinder.

For w_B!=0,

    integral_(R^m) |(w_A,w_B)|^(-2m-sigma) dw_A
                       =c_(m,sigma)|w_B|^(-m-sigma). (NFR3.3)

Let `U(t,x,v)=g(t,x_B,v_B)`. It is bounded and classical on the exact
d-dimensional domains, with the original whole-velocity exterior
convention. Its transport is precisely the active m-dimensional
transport. Using the centered second difference and (NFR3.3), its
d-dimensional collision operator is exactly the m-dimensional operator
with amplitude `a(t,A_N,B_N,w_B)` acting on g at its ACTUAL current
base (t,x_B,v_B). No first-difference conditional interchange is used.

## NFR4. Uniform source error and removal of individual derivative norms

Let

    H_g=sup |D_v^2 g|

on the enlarged current/receiving compact set; this is finite for
each localized g. Equations (NFR3.1)--(NFR3.3) and the base Lipschitz
bound give

    ||T U-I_(k_N)U-h(t,x_B,v_B)||_(L-infinity(Q_d))
                  <=(C L/N)(||g||_infinity+H_g).     (NFR4.1)

For small |w_B| use the centered second-difference bound
`H_g |w_B|^2`; for larger increments use `4||g||_infinity`.
Both are integrable against `|w_B|^(-m-sigma)` because 0<sigma<2.
The bound is uniform over every equation base of Q_d, not only a
strict subcylinder. Compactly supported global phase-classical g
ensures the necessary small-jump margins even as |v_B| approaches one.

Apply the assumed d-dimensional estimate to this SAME function U
for each N, with source equal to its actual residual. Its right-hand
side is at most

    C_* [||g||_infinity+||h||_infinity
                     +(C L/N)(||g||_infinity+H_g)].

The exponent and C_* are independent of N. Restrict its interior
Holder norm to x_A=v_A=0; this is an isometric copy of the entire
m-dimensional interior target. Sending N to infinity proves

    ||g||_(C^alpha(Q'_m))
                 <=C_* (||g||_infinity+||h||_infinity), (NFR4.2)

independently of L and H_g. No limit of g, no convergence of a merely
Borel composition, and no approximation of exterior values occurs
in this step. Only the explicitly bounded residual tends to zero.

## NFR5. Return to every original Borel instance and retain the boundary

Equation (NFR4.2) is exactly the uniform regular-amplitude premise
needed in LAR5. Its fixed-scale tail localization, extremal selection,
and local-to-global covering therefore give the complete unrestricted
m-dimensional target with structural constants only. All constants
introduced by c_(m,sigma) and the dimensional lift depend only on
m,s,lambda,Lambda.

This removes the base-Lipschitz qualification from the LOGICAL
IMPLICATION in NFE. It does not assert that arbitrary original Borel
amplitudes themselves converge under the focal substitution. LAR
first changes the coefficient for the same localized classical
function while paying a uniformly bounded source, and the N limit
is taken only after that individual selection.

In particular, extending the audited normal/Lagrangian focal theorems
uniformly to the displayed nonnormal nilpotent family would already
settle the unrestricted problem in half the dimension. The singular
pencil limit therefore contains a genuine unresolved kinetic problem;
it cannot be dismissed as a harmless spectral-conditioning issue.
