# A positive gray reservoir defeats a source-only field entropy clock

Date: 22 November 2026. Author: `/root`.
Identifier: **GRC35**.
Status: complete auxiliary countertest; independent audit requested.

This is NOT a counterexample to the authoritative Holder problem, to the
native zero-birth construction, or to the identities in FPC/VPC. It shows
that a closing entropy-current inequality cannot follow from the abstract
pointwise complementary-cap source assumptions alone. A nonzero initial
gray reservoir can fuel the field evolution even when its scalar source
tends to zero. A valid native closure must use that reservoir, its source
history, or another genuinely native premise.

## 1. The precise claim being tested

FPC35, `communication_disjoint_power_field_colors_and_complete_current.md`,
exact **344dcc32223b4817dd9fc03417fe81426c4461f4**, and VPC35,
`communication_variable_power_field_entropy_clock.md`, exact
**3f0a1192dfef109341957e59944a743e55322106**, retain the conditional
current premise

    (E')_(fixed p,k)>=-Gamma p E/(T-t)
              -2c(C/H) M^(1/c) E^(1-1/c),       k=c/p, c>=1.       (G1)

Gamma is to be independent of p, k, and the classical stage. This note
tests an UNRESTRICTED interpretation of G1 for every smooth complementary
cap pair and actual common conservative row satisfying

    0<=fi<=H,       max(f0,f1)=H,
    Afi+delta Jfi<=C,
    Afi+delta Jfi<=0 where fi=H.                    (G2)

That interpretation is false. The narrower assertion for the exact
native zero-birth histories is not addressed by this countertest.
VPC itself explicitly labels G1 an unproved premise; no proved VPC
identity is withdrawn here.

## 2. Two velocity bumps with a uniform lower-source inequality

Fix 0<sigma<2 and 0<a<b. Choose 0<delta<a. Write

    nu(dw)=|w|^(-d-sigma)dw,
    Ppsi=(1/2)int(delta_w^2 psi)_+nu,
    Npsi=(1/2)int(delta_w^2 psi)_-nu,
    Jpsi=Ppsi+Npsi.

Choose two translates psi_i of one C-infinity nonnegative bump. Each
equals one at its center v_i, is strictly positive in a small ball
B_i, and vanishes outside its closure. The two closed balls are disjoint.
In particular psi_0 psi_1=0. The centers and radii are fixed.

There is a finite K>=0 such that, SIMULTANEOUSLY for i=0,1 and for EVERY
even source row q(v,w) in [a,b],

             K psi_i+L_q psi_i-delta Jpsi_i>=0.     (G3)

Here is a direct verification. For every row,

    L_q psi_i-delta Jpsi_i
       >=(a-delta)Ppsi_i-(b+delta)Npsi_i=:B_i(v).

Ppsi_i and Npsi_i are continuous: the uniform small-mark C2 bound and
the bounded large-mark tail give dominated convergence. At a boundary
point of the bump, psi_i=0 and all paired differences are nonnegative.
Moreover Ppsi_i>0, since an open set of receiving marks enters the
strictly positive interior. Therefore B_i>0 on that compact boundary,
and hence on a fixed neighborhood of it. At every point outside the
positive support, B_i=(a-delta)Ppsi_i>=0 as well.

The possible negative part of B_i is thus confined to a compact subset
of the positive bump, where psi_i has a positive minimum. Choosing K
larger than sup(-B_i)_+/psi_i on those two compact sets proves G3.
No receiving regularity of q is used. This is also a proof for the full
stable kernel, not just for a finite cutoff.

## 3. Compact phase caps with scalar source tending to zero

Fix a time T>0 and a number m>0 so small that

                       rho:=m exp(KT)<1.           (G4)

Let chi be a C-infinity spatial cutoff with 0<=chi<=1, equal to one
near zero and compactly supported. For R>=1 and fixed H>0 define

    ui,R(t,x,v)=m exp(Kt) chi(x/R) psi_i(v),
    fi,R=H(1-ui,R),       0<=t<=T.                 (G5)

The fields are globally classical, between zero and H, and equal to H
outside a compact phase set. Since the velocity bump supports are
disjoint, at every phase at least one field equals H. Their positive
ui-support closures are separated by the fixed velocity gap between
the two bump closures, uniformly in t and R.

At a fixed sending phase, velocity jumps leave chi(x/R) unchanged.
Consequently G3 gives

    Aui,R-delta Jui,R
      >=m exp(Kt) psi_i(v) R^(-1) v.grad chi(x/R)
      >=-epsilon_R,                                (G6)

where epsilon_R=C_chi/R and C_chi is fixed. The velocity factor is
uniformly bounded on the fixed bump supports, and m exp(Kt)<=rho<1.
Thus G2 holds with

                         C_R=H epsilon_R.           (G7)

At an inactive source ui,R=0, its material derivative is zero and all
paired increments are nonnegative. Hence L_q ui,R>=a Jui,R, which
proves the inactive inequality in G2 without epsilon_R. All true
receiving values and full stable tails are retained.

These statements hold for every row in [a,b]. They therefore allow
the constant a-stable kinetic law, with dX=Vdt, as an elementary actual
common conservative realization. They ALSO hold for the canonical
two-cap selector and any finite-annular/smoothed realization of it of
the DCC type. Such a law has the same full constant stable background
and a finite additional proposal rate at each fixed R. The argument
below does not depend on which of these common laws is chosen.

## 4. Nonzero coarse overlap, exact fine face, and contradiction to G1

Start the pooled base law from the two phases

    z_0=(0,v_0),       z_1=(0,v_1),
    mu_0=(delta_(z_0)+delta_(z_1))/2.

The initial total mass is M=1. For every R, the own ui equals m at
its anchor and the other ui is zero. Fix p0>0, c>=1 and k0=c/p0.
For any fixed positive common initial Gaussian observation let G_i
denote the observation density of z_i. Then

    P=(G0+G1)/2,
    a_i=m^k0 G_i/2,
    E(0)=m^(2c) int P^(1-2p0)(G0/2)^p0(G1/2)^p0>0.             (G8)

This value is independent of R. It is finite because the integrand
is bounded in integral by the total base mass.

Now use exactly the varying powers from VPC:

    p(t)=p0/[1+log(T/(T-t))]^r,       r>1,
    k(t)=c/p(t).

The fixed separated support closures in G5 give the same Gaussian
fine-face estimate as VPC9. In particular E(t) tends to zero faster
than every power of T-t when the largest covariance eigenvalue has
the stated positive-power decay. The favorable parameter-variation
identity VPC6--8 applies exactly to these fields.

If G1 held for every pair satisfying G2 with one structural Gamma,
VPC's valid integrating-factor argument would give

    E(0)^(1/c)<=2 epsilon_R T
                            exp[Gamma p0/(c(r-1))].             (G9)

The right side tends to zero as R tends to infinity. This contradicts
the strictly positive R-independent value in G8. Therefore no such
unrestricted source-only current/copy estimate can hold.

The covariance and power schedule are fixed before taking R to
infinity. All laws are actual conservative full-tail laws. No limiting
law, limiting cap, or exchange of a singular current limit is needed:
the claimed estimate would already give G9 at each finite R.

## 5. The missing resource is identifiable

For this example the pooled gray height is

    D_R=f0,R+f1,R-H=H(1-u0,R-u1,R),
    D_R(0,z_i)=H(1-m).                             (G10)

Thus its initial normalized reservoir is 1-m, NOT zero. The growing
bumps use this reservoir while the scalar source epsilon_R tends to
zero. PGC's correct ledger retains d0=H(1-m):

    E D_R(t)+delta E int(Jf0,R+Jf1,R)
                                      <=H(1-m)+C_R t.

There is no contradiction with that ledger. Nor does this construct
the native original sharp profile: in particular it has no vanishing
own birth at the two anchors and no authoritative sharp-modulus
normalization.

The executable consequence is to seek a current estimate that retains
a gray-height/conditional-information correction or an explicit
history term with an initial contribution controlled by d0/H. It is
not enough to prove a pointwise bound using only G2 and then cite the
native zero-birth condition only after integrating. Some genuine
mathematical use of that condition must enter the argument.

This test leaves open whether the exact native source history supplies
the required correction. It rules out only the broader abstract
closure stated at the start, and preserves every proved FPC, VPC,
SCW, SFG and JNR identity.
