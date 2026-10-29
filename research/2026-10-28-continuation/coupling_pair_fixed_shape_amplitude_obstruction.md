# Amplitude-only scaling of an interior-minimum angular shape

Date: 2026-10-28. Author: /root/final_coupling_audit.
Status: proved necessary obstruction for a specified smooth profile
family in the PCS/PSR safe log criterion. No claim about all profiles.

Fix a periodic C2 angular shape psi_0. Assume its boundary value
strictly exceeds its global minimum:

    psi_0(1)=psi_0(-1)>m:=min psi_0.

For A>=0 consider only amplitude rescalings

    H_A(z)=log S(z)+A psi_0(theta(z)).

There is a finite constant C_*(sigma,psi_0) such that no member of
this family satisfies the strict PCS/PSR safe controlled log
inequality when Lambda-lambda>=C_*. Adding an arbitrary constant
to psi_0 or to A psi_0 does not change this conclusion.

Proof. Choose a finite z_m with psi_0(theta(z_m))=m, and set
gamma=psi_0(1)-m>0. By continuity at the glued boundary, there is
Z such that psi_0(theta(z))>=m+gamma/2 for |z|>=Z. If A is large
enough that A gamma/2>log S(z_m), the value of H_A outside [-Z,Z]
exceeds H_A(z_m), so every global minimizer lies in [-Z,Z]. For A
in the remaining bounded interval, the global-minimum estimate
log S(z_*)<=A osc(psi_0) likewise bounds every minimizer. Thus there
is one compact interval [-Z_*,Z_*] containing every global minimizer
for every A>=0.

At a global minimizer z_*, H_A'=0, centered increments and selected
increments are nonnegative, and favorable reflection contributes
zero. Its transport term is beta z_* S(z_*)^sigma, bounded below by
a fixed -C_T. We show that the positive stable integral of its
centered increment is at least c(1+A), for a fixed c>0.

Comparison with z_m gives

    psi_0(theta(z_*))<=m+log S(z_m)/A

for A>0, because log S(z_*)>=0. For all sufficiently large A this
is at most m+gamma/4. Choose a fixed R sufficiently large that for
every |z_*|<=Z_* and eta in [R,2R], both destinations
z_*+S(z_*)eta and z_*-S(z_*)eta lie outside [-Z,Z], and their S
values are no smaller than S(z_*). Each H_A increment is then at
least A gamma/4. Integrating this fixed positive-measure mark
interval against eta^(-1-sigma)deta yields a lower bound c_1 A.

On the remaining bounded A interval, let M_0 be an upper bound for
A osc(psi_0). The elementary uniform estimate

    H_A(z+S(z)eta)-H_A(z)>=log(|eta|/2)-M_0

holds for |eta|>=2, and likewise for the negative mark. On one fixed
interval with |eta|>=2exp(M_0+1), centered increments are at least
one. Their stable integral is bounded below by a fixed c_0>0.
Combining the two ranges proves the claimed c(1+A) lower bound.

Every safe action at a global minimum therefore satisfies

    L_{H_A}(z_*,action)>=-C_T+(Lambda-lambda)c(1+A).

Strict negativity implies Lambda-lambda<C_T/c. Taking
C_*=C_T/c (or any larger positive constant) proves the assertion.
The argument also covers a nonnegative global minimizer, where
transport is nonnegative and strict negativity fails immediately.

This rules out increasing only the amplitude of any fixed angular
bump whose minimum stays away from the glued endpoint as a route
to arbitrary contrast. A prospective full-contrast construction
must change the angular shape/location as contrast grows, or lie
outside this interior-minimum hypothesis. Boundary-minimum shapes,
contrast-dependent shape changes, and other coupling mechanisms
remain unaddressed by this calculation.
