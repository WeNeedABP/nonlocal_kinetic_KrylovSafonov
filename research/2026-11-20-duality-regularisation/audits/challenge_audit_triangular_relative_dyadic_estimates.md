# Independent audit of triangular relative dyadic estimates

Date: 20 November 2026. Auditor: `/root/native_challenge`.
Candidate: `../notes/mollification_triangular_observer_dyadic_relative_estimates.md`,
exact Git blob **301a78ee51cf9631920dd14fe1927989dab99e2d**.
Complete sources read: candidate; TAF32
**88b7ad126f2be716c60122ff614419979e816454**; SKR28 v2
**d6d1362764f835a282ded962c6af64925e17fe31**; SDP34 v2
**43a0b940e5202ef055057cb3d4a0ec0ec0901d2a**; DPW34
**e9ccd673002837de9caf36ebe45a80c6c05b9b62**. The Hou--Zhang
primary autonomous theorem was independently reopened earlier in this
window for the SDP audit. No original rough-row kernel theorem is used.

Verdict: **NO_GAP_FOUND in the independent-observer scope**.

The slope weight is increasing in h and its dyadic difference is exactly
the two pieces in T2. On [h/2,3h/4], both the original and difference
weights are at least b/4. Removing that common positive Lévy measure
therefore leaves genuine probability convolution factors. Its time
interval has length h/4 and its shear is (X,V) to (X-hV/2,V), so the
normalized shear and its inverse are bounded at kinetic scale. In
particular the original velocity derivative becomes D_v+(h/2)D_x;
both have scale h^-1/sigma. The autonomous relative derivative and
polynomial translation bounds thus transfer to the common factor and,
by convolution, to both full kernels. The exponent 2(d+sigma) is
unchanged, with structural constants depending on the fixed amplitude.

The exact posterior experiment is intermediate law K_(h/2)*mu followed
by its actual independent increment L_h. The variance identity T9 is
therefore literal. Differentiating the quotient gives T10; the second
term is necessary and is bounded by the relative first derivative.
Conditional Cauchy gives precisely h^-2j/sigma times the dyadic drop.
The remaining SDP/DPW calculations use only these verified properties,
so the high-soft-cutoff comparison and both finite-flux inequalities
extend to this observer with their stated scope. A moving R tag still
requires its real profile terms; none is erased by the factorization.

For 0<=r<=h, symmetric second differences and the relative derivative
bound give L1 norm at most C min(1,h^-2/sigma |w|^2). Its full stable
integral is C/h. Thus the constant generators in the inherited TAF
commutator have honest L1 representatives at each positive age, with
no first velocity moment of the input. The commutator may be defined
first on compact smooth input and passed by these L1 estimates; this
does not separately justify an arbitrary physical signed generator
or a spatial boundary operation. The candidate explicitly retains that
additional requirement. The sign in T15 matches TAF11 at m=1.

Finally, setting one Fourier coordinate to zero yields isotropic
stable marginals with intensities proportional respectively to h and
h^(1+sigma). This proves T16 and the corresponding fine-face use.
All of these are properties of the declared independent observation;
the uncoloured adjoint singularity obstruction and the unpaid physical
tail are unaffected.
